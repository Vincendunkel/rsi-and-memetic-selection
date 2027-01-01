"""Run the research suite in a disposable copy and verify its published tables."""
import argparse
import csv
from io import StringIO
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
NOTES = ROOT / "research"
PLOTS = {"verify": "dynamics", "thresholds": "thresholds",
         "finite_memory": "finite_memory", "validation": "validation",
         "route_lottery": "route_lottery"}


def check_documents():
    index = (NOTES/"README.md").read_text(encoding="utf8")
    scripts = re.findall(r"^- \[([a-z_]+\.py)\]", index, re.M)
    actual = sorted(p.name for p in NOTES.glob("*.py"))
    if sorted(scripts) != actual:
        raise ValueError(f"Script index and files differ: {scripts} / {actual}")
    chapters = sorted(NOTES.glob("[0-9]*.md"))
    for i, chapter in enumerate(chapters, 1):
        if int(chapter.name.split("-")[0]) != i or f"({chapter.name})" not in index:
            raise ValueError(f"Missing chapter or link near {chapter.name}")
    for doc in [ROOT/"README.md", *NOTES.glob("*.md")]:
        text = doc.read_text(encoding="utf8")
        for link in re.findall(r"\]\(([^)]+)\)", text):
            if link.startswith(("https://", "http://")):
                continue
            path, _, anchor = link.partition("#")
            target = (doc.parent/path).resolve() if path else doc
            if not target.is_relative_to(ROOT) or not target.is_file():
                raise ValueError(f"Missing local link in {doc.name}: {link}")
            if anchor:
                headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf8"), re.M)
                slugs = [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings]
                if anchor not in slugs:
                    raise ValueError(f"Missing section in {doc.name}: {link}")
    print(f"Checked local links and {len(chapters)} numbered chapters.",flush=True)
    return scripts


def compare_table(path, output):
    expected = list(csv.reader(StringIO(path.read_text(encoding="utf8"))))
    actual = list(csv.reader(StringIO(output)))
    if len(actual) != len(expected) or len(actual)<2:
        raise ValueError(f"Row count mismatch in {path.name}")
    for line,(left,right) in enumerate(zip(expected,actual),1):
        if len(left)!=len(expected[0]) or left!=right:
            raise ValueError(f"{path.name} row {line}: expected {left}, got {right}")
    return len(actual)-1


def run(figures):
    scripts = check_documents()
    tables = {f.name for f in NOTES.glob("*.csv")}
    verified = set()
    count = 0
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
               MKL_NUM_THREADS="1", PYTHONUTF8="1", PYTHONOPTIMIZE="0")
    with TemporaryDirectory() as temp:
        work = Path(temp)/"research"
        work.mkdir()
        for name in [*scripts,*tables]:
            shutil.copyfile(NOTES/name,work/name)
        for name in scripts:
            stem = Path(name).stem
            args = [sys.executable,"-B",name]
            if figures and stem in PLOTS:
                args.append("--plot")
            print(f"Running {name}",flush=True)
            result = subprocess.run(args,cwd=work,env=env,capture_output=True,
                                    text=True,encoding="utf8")
            if result.returncode:
                raise RuntimeError(result.stdout+result.stderr)
            table = ("relay" if stem=="relay_experiment" else stem)+"_results.csv"
            if table in tables:
                count += compare_table(NOTES/table,result.stdout)
                verified.add(table)
            if figures and stem in PLOTS:
                from matplotlib.image import imread
                plot = work/(PLOTS[stem]+".png")
                image = imread(plot)
                if image.shape != imread(NOTES/plot.name).shape or image[:,:,:3].std()<.01:
                    raise ValueError(f"Unexpected rendering: {plot.name}")
                print(f"Rendered {plot.name}",flush=True)
    if tables != verified:
        raise ValueError(f"Unchecked tables: {tables-verified}")
    print(f"Passed {len(scripts)} scripts, {len(tables)} tables and {count} data rows.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--figures",action="store_true")
    run(parser.parse_args().figures)
