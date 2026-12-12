from lint_vi import check_line

def msgs(line):
    out = []
    check_line(line, "x", "notes", out)
    return [(level, m) for level, _, m, _ in out]

assert ("WARN", "mở notes bằng 'Slide trước nói'") in msgs("  - Slide trước nói bốn bước.")
assert msgs("Giờ làm sao đưa mấy nguồn đó cho AI?") == []
print("ok")
