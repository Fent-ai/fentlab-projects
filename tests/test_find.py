from fentlab.find import find
from fentlab.verify import discover


def test_lookup(capsys):
    assert find(["PAUSE"]) == 0
    result = capsys.readouterr().out
    assert "from fentlab.utilities.pause_time import solve" in result
    assert "[start, end)" in result
    assert find(["gesture", "cmake"]) == 0
    assert "native/studio-damp-ease-light-cpp/README.md" in capsys.readouterr().out
    assert find(["haltech"]) == 0
    assert "https://github.com/Fent-ai/Fent" in capsys.readouterr().out
    assert find(["no-such-example"]) == 1


def test_list(capsys):
    assert find([]) == 0
    result = capsys.readouterr().out
    assert all(key in result for key in discover())
