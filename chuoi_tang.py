def longest_growth_streak(revenues):
    if not revenues:
        return (0, None, 0)

    current_len = 1
    current_start = 1
    max_len = 1
    best_start = 1
    comparisons = 0

    for i in range(1, len(revenues)):
        comparisons += 1
        if revenues[i] > revenues[i - 1]:
            current_len += 1
            if current_len > max_len:
                max_len = current_len
                best_start = current_start
        else:
            current_len = 1
            current_start = i + 1

    return max_len, best_start, comparisons


def streak_message(revenues):
    max_len, best_start, _ = longest_growth_streak(revenues)
    if max_len == 0:
        return "Chưa có dữ liệu doanh thu."
    elif max_len == 1:
        return "Chưa có hai ngày liên tiếp nào doanh thu tăng."
    else:
        end_day = best_start + max_len - 1
        return f"Chuỗi ngày doanh thu tăng liên tiếp dài nhất: {max_len} ngày (từ ngày {best_start} đến ngày {end_day})."