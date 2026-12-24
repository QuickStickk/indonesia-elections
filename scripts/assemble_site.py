"""Stage the site: committed code and data, into an ignored folder.

Run: python -m scripts.assemble_site   then   python -m http.server -d _site
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CODE = ("index.html", "css", "js")


def assemble_site(data_dir=ROOT / "data" / "dpr-2024", out_dir=ROOT / "_site",
                  history_dir=ROOT / "data" / "history"):
    data_dir, out_dir = Path(data_dir), Path(out_dir)
    if not (data_dir / "summary.json").exists():
        raise FileNotFoundError("No built data. Run: python -m scripts.build_dpr_2024")
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)
    for name in CODE:
        source = ROOT / name
        if source.is_dir():
            shutil.copytree(source, out_dir / name)
        else:
            shutil.copy2(source, out_dir / name)
    shutil.copytree(data_dir, out_dir / "data" / "dpr-2024",
                    ignore=shutil.ignore_patterns("validation-report.json"))
    shutil.copytree(history_dir, out_dir / "data" / "history")
    return out_dir


if __name__ == "__main__":
    print(assemble_site())
    sys.exit(0)
