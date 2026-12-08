import argparse
from gradebook.errors import GradebookError
from gradebook.parsing import load_file
from gradebook.models import TraineeRecord
from gradebook.reports import list_records
from pathlib import Path
from gradebook.storage import save, load as load_state
from gradebook.reports import list_records, summarise
from gradebook.storage import save
from gradebook.services import fetch
import sys
STATE_FILE = "gradebook.json"

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="gradebook",
        description="Trainee Gradebook CLI",
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True,
    )

    # load command
    load_parser = subparsers.add_parser(
        "load",
        help="Load records from a text file",
    )
    load_parser.add_argument("path")

    # add command
    add_parser = subparsers.add_parser(
        "add",
        help="Add a trainee record",
    )
    add_parser.add_argument("name")
    add_parser.add_argument("score", type=int)

    # list command
    list_parser = subparsers.add_parser(
        "list",
        help="Display trainee records",
    )
    list_parser.add_argument(
        "--passing",
        action="store_true",
    )

    # report command
    subparsers.add_parser(
        "report",
        help="Display gradebook statistics",
    )

    # fetch command
    fetch_parser = subparsers.add_parser(
        "fetch",
        help="Fetch supplementary trainee information",
    )
    fetch_parser.add_argument("id", type=int)

    # save command
    save_parser = subparsers.add_parser(
        "save",
        help="Save records to JSON",
    )
    save_parser.add_argument("path")

    # load-state command
    state_parser = subparsers.add_parser(
        "load-state",
        help="Restore records from JSON",
    )
    state_parser.add_argument("path")

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    records = (
    load_state(STATE_FILE)
    if Path(STATE_FILE).exists()
    else []
)
    try:
        if args.command == "load":
            records = load_file(args.path)
            save(records, STATE_FILE)
            print(f"Loaded {len(records)} records")

        elif args.command == "add":
            record = TraineeRecord(args.name, args.score)
            records.append(record)

            save(records, STATE_FILE)

            print(f"Added {record.name} with score {record.score}")

        elif args.command == "list":
            sorted_records = list_records(records, args.passing)

            for record in sorted_records:
                print(f"{record.name}: {record.score} ({record.grade})")

        elif args.command == "report":
            summary = summarise(records)

            print(f"Total trainees: {summary['count']}")
            print(f"Average score: {summary['mean']:.2f}")
            print(f"Minimum score: {summary['min']}")
            print(f"Maximum score: {summary['max']}")
            print("Grade distribution:")

            for grade, count in summary["grades"].items():
                print(f"  {grade}: {count}")

        elif args.command == "save":
                save(records, args.path)
                print(f"Records saved to {args.path}")


        elif args.command == "load-state":
                records = load_state(args.path)
                save(records, STATE_FILE)
                print(f"Loaded {len(records)} records from {args.path}")
        
        elif args.command == "fetch":
                result = fetch(args.id)

                if result is not None:
                    print(result)
                else:
                    print("Unable to fetch trainee information.")


        return 0

    except GradebookError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())