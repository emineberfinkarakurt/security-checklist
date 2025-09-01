import subprocess, sys, json, pathlib

def test_cli_json_runs(tmp_path):
    out_file = tmp_path / "o.json"
    cmd = [sys.executable, "-m", "src.seccheck.cli", "--output", str(out_file)]
    subprocess.check_call(cmd)
    data = json.loads(out_file.read_text(encoding="utf-8"))
    assert isinstance(data, list)
    # En azından kod alanı olan bir öğe bekleriz
    assert any("code" in item for item in data)
