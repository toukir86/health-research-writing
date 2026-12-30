"""Run from any directory with Python 3.9+."""
from pathlib import Path
import re, sys, zipfile

root = Path(__file__).resolve().parents[1]
name = "health-research-writing"
paths = ["SKILL.md", "references/workshop.md", "agents/openai.yaml", "LICENSE.md"]
data = {name + "/" + p: (root / p).read_bytes().replace(b"\r\n", b"\n") for p in paths}
skill, guide, agent, license_text = [v.decode() for v in data.values()]
header = skill.split("---", 2)[1]
assert "name: " + name in header and "description: " in header
assert "references/workshop.md" in skill and "$" + name in agent
assert re.findall(r"^## (\d+)\.", guide, re.M) == list(map(str, range(1, 13)))
assert len(set(re.findall(r"https://ehsanx.github.io/Scientific-Writing-for-Health-Research/[\w-]+\.html", guide))) == 12
for doc in [skill, guide, license_text, (root / "README.md").read_text(encoding="utf8")]:
    for credit in ["Ehsan Karim", "Dahn Jeong", "Fardowsa Yusuf", "creativecommons.org/licenses/by/4.0/"]:
        assert credit in doc, credit
archive = root / "dist" / (name + ".zip")
if "--build" in sys.argv:
    archive.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(archive, "w") as z:
        for path, body in data.items():
            z.writestr(zipfile.ZipInfo(path), body, compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(archive) as z:
    assert sorted(z.namelist()) == sorted(data)
    for path, body in data.items():
        assert z.read(path) == body, path
print("Verified package contents, attribution, 12 chapters and skill metadata")
