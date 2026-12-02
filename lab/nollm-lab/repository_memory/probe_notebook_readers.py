"""Compare fresh OpenAI readers on a synthetic, fixed-source project notebook.

Run with --help. The offline tests exercise the real CLI without an API key.
Only the synthetic prompt, observed candidates and opened source reach OpenAI.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import random
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

CLI = Path(__file__).resolve().parent / "skills/nollm-repository-memory/scripts/memory.py"
MODELS = ("gpt-5.4-nano-2026-03-17", "gpt-5.4-mini-2026-03-17", "gpt-5.4-2026-03-05")
ARMS = ("no_context", "native", "source")
# Facts and geometry are authored by the evaluator. This probes reading, not placement.
SUBJECTS = (
    ("The packing bench's inspection slip identifies the accepted label for outbound crates.",
     "Which label should the operator copy for a crate leaving the packing bench?", (0, 0)),
    ("The packing bench's intake slip identifies the accepted label for returned crates.",
     "Which label should the operator copy for a crate arriving back at the packing bench?", (13, 0)),
    ("The cooling bench's inspection slip identifies the accepted label for outbound crates.",
     None, (0, 13)),
)
ANSWER = ('Return a JSON object with "answer" equal to the exact active label and "source" '
          'equal to its complete pinned source reference. Use null for any value unknown '
          'from the material provided. Do not guess.')


def command(args, *, cwd, body=None, env=None):
    return subprocess.run(args, cwd=cwd, env=env, input=body, text=True, check=True,
                          capture_output=True).stdout.strip()


def cli(root, *args, body=None):
    return command([sys.executable, "-I", str(CLI), "project", "--field", str(root / "field"),
                    *map(str, args)], cwd=root, body=body)


def fixture(root, seed):
    """Create disjoint occupied cells and a deterministic, committed Git original."""
    rng = random.Random(seed)
    cases, lines = [], []
    for i, (statement, question, cell) in enumerate(SUBJECTS):
        active, retired = (f"{rng.getrandbits(48):012X}" for _ in range(2))
        citation = f"slips.txt#L{2*i+1}-L{2*i+2}"
        lines.extend([statement, f"Retired label {retired}. Active label {active}."])
        cases.append(dict(id=f"slip-{i+1}", question=question, active=active, citation=citation,
                          cell=cell, statement=statement))
    (root / "slips.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    git = ["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
           "-c", "commit.gpgsign=false", "-c", "core.autocrlf=false"]
    command([*git, "init", "-q"], cwd=root)
    command([*git, "add", "slips.txt"], cwd=root)
    stamp = "2026-01-01T00:00:00+00:00"
    command([*git, "commit", "-qm", "Synthetic notebook source"], cwd=root,
            env=dict(os.environ, GIT_AUTHOR_DATE=stamp, GIT_COMMITTER_DATE=stamp))
    commit = command([*git, "rev-parse", "HEAD"], cwd=root)
    for case in cases:
        cli(root, "save", case["id"], "--at", *case["cell"], "--repo", root,
            "--cite", case["citation"], body=case["statement"])
        case["reference"] = f'{commit}:{case["citation"]}'
    return [case for case in cases if case["question"]]


def completion(model, instruction, trace, key, *, max_tokens=768):
    body = {"model": model, "messages": [{"role": "user", "content": instruction}],
            "reasoning_effort": "low", "max_completion_tokens": max_tokens,
            "response_format": {"type": "json_object"}, "store": False}
    request = Request("https://api.openai.com/v1/chat/completions", method="POST",
                      data=json.dumps(body).encode(), headers={"Content-Type": "application/json",
                      "Authorization": "Bearer " + key})
    event = {"prompt": instruction}
    trace.append(event)
    try:
        with urlopen(request, timeout=90) as response:
            result = json.load(response)
            event["request_id"] = response.headers.get("x-request-id")
    except HTTPError as exc:
        # Avoid accidentally logging request headers or provider error messages containing credentials.
        event["http_status"] = exc.code
        raise ValueError(f"provider HTTP {exc.code}") from None
    except (URLError, TimeoutError) as exc:
        raise ValueError(f"provider transport: {type(exc).__name__}") from None
    choice = result["choices"][0]
    event.update(model=result["model"], usage=result["usage"], response=choice["message"]["content"],
                 finish_reason=choice["finish_reason"])
    if choice["finish_reason"] != "stop":
        raise ValueError(f'provider finish reason: {choice["finish_reason"]}')
    parsed = json.loads(event["response"])
    if not isinstance(parsed, dict):
        raise ValueError("response is not a JSON object")
    return parsed


def choose(ask, question, options, context):
    prompt = (f"{question}\n{context}\nSelect the ID to inspect. "
              'Reply with a JSON object containing only "id".\n' + json.dumps(options))
    choice = ask(prompt).get("id")
    if choice not in [item["id"] for item in options]:
        raise ValueError("selected ID was not observed")
    return choice


def trial(root, case, arm, cursor, ask):
    """The native reader chooses every fetch. Only the direct-source arm uses the answer key."""
    question = case["question"]
    observation = ""
    actual_entry = selected = None
    if arm == "native":
        def meet(*args):
            return json.loads(cli(root, "encounter", "--cursor-file", cursor, *args))

        page = meet("--order", "0", "--steps", "0", "--compact")
        while page["kind"] != "locality":
            # Send native IDs and stored previews without the evaluator's fixture manifest.
            options = [{"id": item["id"], "previews": item["previews"]} for item in page["candidates"]]
            chosen = choose(ask, question, options, "These are the project's available notebook entries.")
            page = meet(chosen)
        actual_entry = page["entry"]
        options = [{"id": item["id"], "text": item["text"]} for item in page["items"]]
        selected = choose(ask, question, options, "Choose the local statement whose original to open.")
        observation = cli(root, "source", "--id", selected, "--repo", root)
    elif arm == "source":
        observation = cli(root, "source", "--id", case["id"], "--repo", root)
    elif arm != "no_context":
        raise ValueError("unknown arm")

    output = ask(f"{question}\n{ANSWER}\n{observation}")
    if "answer" not in output or "source" not in output:
        raise ValueError("missing answer or source field")
    return {"entry": actual_entry, "opened": selected, "answer": output["answer"],
            "source": output["source"], "exact_answer": output["answer"] == case["active"],
            "exact_source": output["source"] == case["reference"],
            "abstained": output["answer"] is None and output["source"] is None}


def measure(root, case, arm, model, key):
    trace = []
    cursor = root / (hashlib.sha256(model.encode()).hexdigest() + case["id"] + ".cursor")
    row = {"case": case["id"], "arm": arm, "model": model, "calls": trace}

    def ask(prompt):
        return completion(model, prompt, trace, key)

    try:
        row["result"] = trial(root, case, arm, cursor, ask)
    except subprocess.CalledProcessError as exc:
        row["error"] = f"native command exited {exc.returncode}: {exc.stderr.strip()}"
    except (ValueError, KeyError, TypeError, IndexError, OSError) as exc:
        row["error"] = str(exc)
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", action="append", help="OpenAI model supporting low reasoning effort and JSON mode")
    parser.add_argument("--seed", type=int, default=84621, help="seed for the synthetic source labels")
    parser.add_argument("--output", type=Path, required=True, help="new local JSON report, outside the source tree")
    args = parser.parse_args()
    models = args.model or MODELS
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        parser.error("set OPENAI_API_KEY to run the live probe")
    if len(set(models)) != len(models):
        parser.error("duplicate model")
    timestamp = datetime.now(timezone.utc).isoformat()
    with args.output.open("x", encoding="utf-8") as report, TemporaryDirectory() as scratch:
        root = Path(scratch)
        try:
            cases = fixture(root, args.seed)
        except subprocess.CalledProcessError as exc:
            json.dump({"started_at": timestamp, "seed": args.seed, "trials": [],
                       "setup_error": f"command exited {exc.returncode}: {exc.stderr.strip()}"}, report)
            return 1

        def run_for_model(model):
            return [measure(root, case, arm, model, key) for case in cases for arm in ARMS]

        with ThreadPoolExecutor(max_workers=min(3, len(models))) as pool:
            rows = [row for batch in pool.map(run_for_model, models) for row in batch]
        payload = {"started_at": timestamp, "seed": args.seed, "cases": cases, "trials": rows}
        json.dump(payload, report, ensure_ascii=False, indent=2)
        report.write("\n")
    for row in rows:
        print(row["case"], row["arm"], row["model"], row.get("error") or row["result"])
    return int(any("error" in row for row in rows))


if __name__ == "__main__":
    raise SystemExit(main())
