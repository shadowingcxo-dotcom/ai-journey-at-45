import argparse
import json
from pathlib import Path

from episodes.ep004.import_tickets import partition_tickets


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("ticket_file", type=Path, help="Path to the ticket JSON file")
    parser.add_argument("--validate-only", action="store_true", help="Check tickets without writing an output file")
    parser.add_argument("--output", type=Path, help="New JSON file for accepted tickets")
    args = parser.parse_args()

    if not args.validate_only and args.output is None:
        parser.error("--output is required when importing tickets")

    try:
        with args.ticket_file.open(encoding="utf-8") as source:
            tickets = json.load(source)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    if not isinstance(tickets, list) or not all(isinstance(ticket, dict) for ticket in tickets):
        parser.error("ticket JSON must be an array of objects")

    valid_tickets, rejected_tickets = partition_tickets(tickets)
    print(f"有效工单: {len(valid_tickets)}")
    print(f"待补正工单: {len(rejected_tickets)}")

    if args.validate_only:
        print("只校验，未写入文件")
        return

    output_text = json.dumps(valid_tickets, ensure_ascii=False, indent=2) + "\n"
    try:
        with args.output.open("x", encoding="utf-8") as output:
            output.write(output_text)
    except OSError as error:
        parser.error(str(error))
    print(f"已导入 {len(valid_tickets)} 条工单")


if __name__ == "__main__":
    main()
