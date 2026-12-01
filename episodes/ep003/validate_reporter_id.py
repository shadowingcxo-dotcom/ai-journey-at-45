def is_valid_reporter_id(reporter_id: str | None) -> bool:
    """Check whether the reporter ID contains only digits."""
    if reporter_id is None:
        return False

    # TODO: Check that the ID contains only digits.
    return reporter_id.isdigit()


if __name__ == "__main__":
    examples = [
        ("有效 ID", {"reporter_id": "123"}),
        ("缺少 ID", {}),
        ("只有空格", {"reporter_id": "   "}),
        ("含有字母", {"reporter_id": "12A"}),
    ]
    for label, ticket in examples:
        reporter_id = ticket.get("reporter_id")
        print(f"{label}: {is_valid_reporter_id(reporter_id)}")
