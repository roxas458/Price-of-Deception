"""Stage mod-owned files into a separate overlay directory."""
import argparse
import shutil
from pathlib import Path

def stage(source, destination):
    source = source.resolve()
    destination = destination.resolve()
    if destination.exists():
        raise FileExistsError("Choose a new overlay directory")
    if source == destination or source in destination.parents:
        raise ValueError("Destination must be outside source")
    if not (source / "scripts" / "pod_campaign.script").is_file():
        raise ValueError("Missing campaign files")
    shutil.copytree(source, destination / "gamedata")
    return destination

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    source = Path(__file__).resolve().parents[1] / "gamedata"
    stage(source, args.destination)
    print("Overlay staged. Engine configuration and spawn integration still required.")

if __name__ == "__main__":
    main()
