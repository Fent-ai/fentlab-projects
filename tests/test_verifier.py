"""Exercise the failure path as well as the published results."""

import pytest

from fentlab import transfer, verify
from fentlab.samples import network


def test_component_failure_makes_command_fail(monkeypatch, capsys):
    from fentlab.utilities import pause_time

    monkeypatch.setattr(pause_time, "solve", lambda rows: 6)
    assert verify.run() == 1
    output = capsys.readouterr()
    assert "FAIL" in output.out
    assert "utilities.pause_time practice #1: expected 7, got 6" in output.err


def test_error_isolated_to_one_component(monkeypatch, capsys):
    from fentlab.engineering import P0003

    def broken(rows):
        raise RuntimeError("broken calculation")

    monkeypatch.setattr(P0003, "solve", broken)
    assert verify.run() == 1
    output = capsys.readouterr()
    assert "broken calculation" in output.err
    assert "utilities.throughput" in output.out


def test_no_silent_skips(monkeypatch):
    original = verify.discover()
    monkeypatch.setattr(verify, "discover", lambda: original + ["network.extra"])
    with pytest.raises(ValueError, match="network.extra"):
        verify.panels()
    monkeypatch.setattr(verify, "discover", lambda: original[1:])
    with pytest.raises(ValueError, match=original[0]):
        verify.panels()


def test_wrong_type_is_a_failure():
    assert not verify.equal(True, 1)
    assert not verify.equal([1, None], [True, None])


def test_replay(capsys):
    assert transfer.replay() == 0
    assert "repairs 2/9 vs 0/16 | gap 22 percentage points" in capsys.readouterr().out


def test_network_denominators():
    rows = network()
    tcp = [r for r in rows if r[2] == 1]
    assert (len(rows), len(tcp), sum(row[0] == 2 for row in tcp)) == (599, 308, 20)
