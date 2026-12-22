"""Read-only preflight for a user-selected classic CoP installation."""
import argparse
from pathlib import Path

def inspect(root):
    root = Path(root)
    return {
        "root": root.is_dir(),
        "fsgame": (root / "fsgame.ltx").is_file(),
        "archives": any(p.is_file() for p in (root / "resources").glob("*.db*")),
        "bin": (root / "bin").is_dir() or (root / "bin_x64").is_dir(),
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("game_directory", type=Path)
    args = parser.parse_args()
    checks = inspect(args.game_directory)
    for name, ok in checks.items():
        print(name, "OK" if ok else "NOT FOUND")
    print("Preflight only: edition, version and OpenXRay compatibility require manual verification.")
    return 0 if all(checks.values()) else 1

if __name__ == "__main__":
    raise SystemExit(main())
