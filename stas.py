def check_winners(scores, student_scores):
    all_scores = scores.c()
    first_place = max(all_scores)
    all_scores.remove(first_place)

    second_place = max(all_scores)
    all_scores.remove(second_place)

    third_place = max(all_scores)

    if student_scores == first_place or student_scores == second_place or student_scores == third_place:
        print("В топ - 3")
    else:
        print("Не в топ - 3")

scores = [20, 48, 52, 38, 36, 13, 7, 41, 34, 24, 5, 51, 9, 14, 28,]
 