from episodes.ep001.request_title import normalize_title


ticket = {
    "title": "  无法打开报表  ",
    "error_message": "页面提示没有访问权限",
    "reporter_id": "user-001",
}

# 在这里取出标题，交给 normalize_title。
print(normalize_title(ticket["title"]))
