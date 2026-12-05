import argparse
import json
from pathlib import Path


def summarize(runs):
    durations = [run["seconds"] for run in runs if run["status"] == "ok"]
    return {
        "successful_runs": len(durations),
        "average_seconds": sum(durations) / len(durations),
    }


def main():
    parser = argparse.ArgumentParser(description="Summarize task durations.")
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    runs = json.loads(args.input.read_text(encoding="utf-8"))
    print(json.dumps(summarize(runs)))


if __name__ == "__main__":
    main()
