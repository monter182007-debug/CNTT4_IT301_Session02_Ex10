from chuoi_tang import longest_growth_streak, streak_message

thang_11 = [12, 15, 15, 18, 21, 25, 20, 22, 30]

print(f"Tháng 11: {longest_growth_streak(thang_11)}")
print(streak_message(thang_11))
print(streak_message([10, 20, 30, 5, 8]))
print(streak_message([10, 10, 10]))
print(streak_message([5, 2, 12, 15, 18, 21, 1]))
print(streak_message([100]))
print(streak_message([]))

