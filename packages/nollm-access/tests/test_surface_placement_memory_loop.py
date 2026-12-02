import inspect

import pytest

from nollm_access import AccessConsistencyError, AccessMemoryLoop, FileHandleStore, FileStatementStore, MemoryStatement
from nollm_core import CoreRuntime


ORIGIN = {"profile_id": "default_dream_v1", "chart_id": "default", "layer": 0, "q": 0, "r": 0, "phase": None}


def placement(statement_id: str, action: str, candidate_id: str) -> dict[str, object]:
    return {
        "schema_version": "nollm_openclaw_surface_placement_v1",
        "outcome": "apply",
        "decision": {"statement_id": statement_id, "action": action, "candidate_id": candidate_id, "reason_text": "fixture"},
    }


def apply(loop: AccessMemoryLoop, statement_id: str, content: str, action: str, candidate_id: str, entry=None):
    return loop.apply_placement(
        MemoryStatement(statement_id, content),
        placement(statement_id, action, candidate_id),
        f"request:{statement_id}",
        entry,
    )


def test_candidates_are_unique_bounded_content_independent_and_have_six_laterals(tmp_path, monkeypatch):
    with AccessMemoryLoop(tmp_path) as loop:
        first = loop.placement_candidates(None, "candidates:first")
        assert [(item["candidate_id"], item["relation_kind"]) for item in first] == [("placement:expand:0", "expand_surface")]
        apply(loop, "a1", "alpha", "expand_surface", "placement:expand:0")
        monkeypatch.setattr(FileStatementStore, "get", lambda *_args: (_ for _ in ()).throw(AssertionError("candidate generation read statement text")))
        candidates = loop.placement_candidates(ORIGIN, "candidates:local")
        again = loop.placement_candidates(ORIGIN, "candidates:different-query-not-input")
    assert candidates == again
    assert len(candidates) == 8
    assert all(set(item["occupancy"]) == {"count", "band"} for item in candidates)
    assert all("density_state" not in item["occupancy"] for item in candidates)
    laterals = [item["geometry_address"] for item in candidates if item["relation_kind"] == "lateral_ring_1"]
    assert [(item["q"], item["r"]) for item in laterals] == [(-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0)]


def test_new_local_rejects_an_occupied_lateral_without_writing(tmp_path):
    with AccessMemoryLoop(tmp_path) as loop:
        first = apply(loop, "a1", "origin", "expand_surface", "placement:expand:0")
        assert set(first["operation_timing"]) == {
            "decision_validation_us", "decision_validation_ms",
            "statement_persist_us", "statement_persist_ms",
            "core_apply_us", "placement_apply_ms",
            "handle_bind_us", "handle_bind_ms", "durable_readback_us",
        }
        assert all(type(value) is int and value >= 0 for value in first["operation_timing"].values())
        assert first["durable_commit"]["verified"] is True
        assert first["durable_commit"]["reopen_verified"] is True
        assert first["durable_commit"]["statement_id"] == "a1"
        assert first["durable_commit"]["atom_id"] == "a1"
        entry = first["handle"]["geometry_address"]
        occupied = apply(loop, "a2", "occupied", "new_local", "placement:lateral:0", entry)
        with pytest.raises(ValueError, match="occupied candidate"):
            apply(loop, "bad", "must not persist", "new_local", "placement:lateral:0", entry)
    assert not FileStatementStore(tmp_path).exists("bad")
    assert occupied["core_write_count"] == 1


def test_readback_failure_never_returns_completed_durable_memory(tmp_path, monkeypatch):
    original_get = CoreRuntime.get

    def failed_readback(core, handle):
        raise OSError("readback unavailable")

    monkeypatch.setattr(CoreRuntime, "get", failed_readback)
    with AccessMemoryLoop(tmp_path) as loop:
        result = apply(loop, "readback", "durable payload", "expand_surface", "placement:expand:0")
    monkeypatch.setattr(CoreRuntime, "get", original_get)
    assert result["outcome"] == "committed_but_readback_unavailable"
    assert result["durable_commit"]["verified"] is False
    assert result["durable_commit"]["commit_state"] == "committed_but_readback_unavailable"
    assert len(result["durable_commit"]["readback_errors"]) == 2
    assert FileStatementStore(tmp_path).exists("readback")
    assert FileHandleStore(tmp_path).exists("readback")


def test_transient_post_commit_readback_failure_reopens_and_verifies(tmp_path, monkeypatch):
    original_get = CoreRuntime.get
    calls = 0

    def fail_once(core, handle):
        nonlocal calls
        calls += 1
        if calls == 1:
            raise OSError("transient readback unavailable")
        return original_get(core, handle)

    monkeypatch.setattr(CoreRuntime, "get", fail_once)
    with AccessMemoryLoop(tmp_path) as loop:
        result = apply(loop, "readback", "durable payload", "expand_surface", "placement:expand:0")

    assert result["outcome"] == "applied"
    assert result["durable_commit"]["commit_state"] == "reopen_verified"
    assert result["durable_commit"]["readback_attempt_count"] == 2


def test_admitted_statement_reopen_verification_is_access_owned(tmp_path):
    with AccessMemoryLoop(tmp_path) as loop:
        apply(loop, "verified", "durable payload", "expand_surface", "placement:expand:0")
        assert loop.verify_admitted_statements(["verified"]) == {
            "status": "verified",
            "statement_ids": ["verified"],
            "reopen_verified": True,
        }
        with pytest.raises(ValueError, match="unique"):
            loop.verify_admitted_statements(["verified", "verified"])


def test_expand_surface_is_geometry_only_and_respects_minimum_distance(tmp_path):
    with AccessMemoryLoop(tmp_path) as loop:
        first = apply(loop, "alpha:any-id", "alpha", "expand_surface", "placement:expand:0")
        candidate = next(item for item in loop.placement_candidates(first["handle"]["geometry_address"], "second") if item["relation_kind"] == "expand_surface")
        second = apply(loop, "same-shape-different-id", "unrelated", "expand_surface", candidate["candidate_id"], first["handle"]["geometry_address"])
    left = first["handle"]["geometry_address"]
    right = second["handle"]["geometry_address"]
    assert AccessMemoryLoop._physical_distance_squared_q32(
        AccessMemoryLoop._cell(left), AccessMemoryLoop._cell(right)
    ) >= 3 * 4 * 4 * (1 << 32)
    assert "statement" not in inspect.signature(AccessMemoryLoop._expand_surface_frontier).parameters


def test_physical_frontier_metric_rejects_nondefault_or_nonzero_layer():
    origin = AccessMemoryLoop._cell(ORIGIN)
    for invalid in (
        {**ORIGIN, "profile_id": "eisenstein_exact_v1"},
        {**ORIGIN, "layer": 1},
    ):
        with pytest.raises(ValueError, match="physical plane"):
            AccessMemoryLoop._physical_distance_squared_q32(origin, AccessMemoryLoop._cell(invalid))


def test_surface_entries_recall_separated_localities(tmp_path):
    with AccessMemoryLoop(tmp_path) as loop:
        a1 = apply(loop, "a1", "Alpha release window", "expand_surface", "placement:expand:0")
        a2 = apply(loop, "a2", "Alpha risk review", "new_local", "placement:lateral:0", a1["handle"]["geometry_address"])
        b1 = apply(loop, "b1", "Cafe closes at six", "expand_surface", "placement:expand:0", a1["handle"]["geometry_address"])
        alpha = loop.local_context([a1["handle"]["geometry_address"]], "recall:alpha")
        office = loop.local_context([b1["handle"]["geometry_address"]], "recall:office")
    assert {item["statement_id"] for item in alpha} == {"a1", "a2"}
    assert {item["statement_id"] for item in office} == {"b1"}


def test_candidate_rejection_and_frontier_failure_leave_no_statement(tmp_path, monkeypatch):
    with AccessMemoryLoop(tmp_path) as loop:
        with pytest.raises(ValueError, match="unavailable candidate"):
            apply(loop, "bad", "bad", "expand_surface", "invented:1")
        monkeypatch.setattr(loop, "_expand_surface_frontier", lambda *_args: (_ for _ in ()).throw(RuntimeError("full")))
        with pytest.raises(RuntimeError, match="full"):
            apply(loop, "full", "full", "expand_surface", "placement:expand:0")
    assert not FileStatementStore(tmp_path).exists("bad")
    assert not FileStatementStore(tmp_path).exists("full")


@pytest.mark.parametrize("failure_owner", ["core", "handle"])
def test_core_and_handle_failures_roll_back_without_orphan(tmp_path, monkeypatch, failure_owner):
    if failure_owner == "core":
        owner, operation = CoreRuntime, "apply_batch"
    else:
        owner, operation = FileHandleStore, "replace_handles"
    write = getattr(owner, operation)

    def fail_after_write(*args, **kwargs):
        monkeypatch.setattr(owner, operation, write)
        write(*args, **kwargs)
        raise OSError(f"{failure_owner} failure")

    monkeypatch.setattr(owner, operation, fail_after_write)
    with AccessMemoryLoop(tmp_path) as loop:
        with pytest.raises(OSError, match=f"{failure_owner} failure"):
            apply(loop, "failed", "failed", "expand_surface", "placement:expand:0")
    assert not FileStatementStore(tmp_path).exists("failed")
    with pytest.raises(KeyError):
        FileHandleStore(tmp_path).get("failed")
    with CoreRuntime(tmp_path) as core:
        assert core.placement_count() == 0


@pytest.mark.parametrize("mode", ["single", "batch"])
def test_uncertain_placement_keeps_original_through_reopen(tmp_path, monkeypatch, mode):
    statement = MemoryStatement("candidate", "An original still needed by a pending placement.")
    replace_handles = FileHandleStore.replace_handles

    def lost_acknowledgement(*args, **kwargs):
        replace_handles(*args, **kwargs)
        raise OSError("binding acknowledgement lost")

    def unavailable_rollback(*args):
        raise OSError("rollback unavailable")

    with AccessMemoryLoop(tmp_path) as loop, monkeypatch.context() as fault:
        fault.setattr(FileHandleStore, "replace_handles", lost_acknowledgement)
        fault.setattr(FileHandleStore, "import_handle_state", unavailable_rollback)
        fault.setattr(CoreRuntime, "import_cell_state", unavailable_rollback)
        if mode == "single":
            with pytest.raises(AccessConsistencyError) as rejected:
                apply(loop, statement.statement_id, statement.content_utf8, "expand_surface", "placement:expand:0")
            assert rejected.value.commit_state == "commit_state_unknown"
        else:
            view = loop.batch_placement_view("observe")
            decision = {"statement_id": statement.statement_id, "outcome": "apply",
                        "action": "expand_surface", "candidate_id": view["candidates"][0]["candidate_id"],
                        "reason_text": "fixture"}
            result = loop.apply_batch_placements([statement], [decision], "batch", view["view_fingerprint"])
            assert result["outcomes"][0]["commit_state"] == "commit_state_unknown"
        handle = FileHandleStore(tmp_path).get(statement.statement_id)
        with CoreRuntime(tmp_path) as core:
            assert core.get(handle).payload_utf8 == statement.content_utf8
        assert FileStatementStore(tmp_path).get(statement.statement_id) == statement
        assert (tmp_path / "access/reorganization.pending.json").is_file()

    with AccessMemoryLoop(tmp_path) as reopened, pytest.raises(KeyError):
        reopened.binding(statement.statement_id)
    assert not (tmp_path / "access/reorganization.pending.json").exists()
    assert FileStatementStore(tmp_path).get(statement.statement_id) == statement
    with CoreRuntime(tmp_path) as core:
        assert core.placement_count() == 0
