import json
from pathlib import Path

from episodes.ep003.validate_reporter_id import is_valid_reporter_id


def partition_tickets(tickets):
    valid_tickets = []
    rejected_tickets = []
    for ticket in tickets:
        reporter_id = ticket.get("reporter_id")
        if isinstance(reporter_id, str) and is_valid_reporter_id(reporter_id):
            valid_tickets.append(ticket)
        else:
            rejected_tickets.append(ticket)
    return valid_tickets, rejected_tickets


if __name__ == "__main__":
    ticket_file = Path(__file__).with_name("tickets.json")
    with ticket_file.open(encoding="utf-8") as source:
        tickets = json.load(source)

    print(f"读取记录数: {len(tickets)}")
    valid_tickets, rejected_tickets = partition_tickets(tickets)
    print(f"有效工单: {len(valid_tickets)}")
    for ticket in rejected_tickets:
        print(f"待补正: {ticket['title']}（缺少有效的报错人 ID）")
