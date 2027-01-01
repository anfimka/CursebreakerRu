"""Check the exact release contents. Pass --output to create separate downloads."""
import argparse
import hashlib
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
PACKAGES = {
    "CursebreakerRu": [
        "CursebreakerRu.dll",
        "ru_localization.json",
        "ModLocalization.dll",
        "Mods/Common.json",
        "Mods/BetterUI.json",
        "Mods/BuffsReworked.json",
        "Mods/GatheringSpeed.json"
    ]
}


def project(name):
    return ROOT


def check(name):
    base = project(name) / "dist" / name
    found = {p.relative_to(base).as_posix() for p in base.rglob("*") if p.is_file()}
    if found != set(PACKAGES[name]):
        raise ValueError(f"{name}: missing or extra files: {found ^ set(PACKAGES[name])}")
    for child in found:
        path = base / child
        if not path.stat().st_size or not path.resolve().is_relative_to(base.resolve()):
            raise ValueError(path)
    print(f"{name}: {len(found)} files")
    return base


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="new directory for release assets")
    parser.add_argument("--only", choices=PACKAGES, nargs="+")
    args = parser.parse_args()
    packages = {n: check(n) for n in args.only or PACKAGES}
    if not args.output:
        return
    args.output.mkdir(parents=True, exist_ok=False)
    digests = []
    for name, folder in packages.items():
        dest = args.output / (name+".zip")
        with ZipFile(dest, "x", ZIP_DEFLATED) as z:
            z.write(ROOT / "LICENSE-ModLocalization.txt", name+"/LICENSE-ModLocalization.txt")
            if name == "CursebreakerRu":
                z.write(ROOT / "THIRD_PARTY.md", name+"/THIRD_PARTY.md")
            for file in PACKAGES[name]:
                z.write(folder / file, name+"/"+file)
        with ZipFile(dest) as z:
            files = PACKAGES[name] + ["LICENSE-ModLocalization.txt"]
            if name == "CursebreakerRu":
                files.append("THIRD_PARTY.md")
            if z.testzip() or set(z.namelist()) != {name+"/"+file for file in files}:
                raise ValueError(dest)
        digests.append(hashlib.sha256(dest.read_bytes()).hexdigest()+"  "+dest.name)
    (args.output/"SHA256SUMS.txt").write_text("\n".join(digests)+"\n", encoding="ascii")


if __name__ == "__main__":
    main()
