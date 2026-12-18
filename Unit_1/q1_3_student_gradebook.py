# Name: Sagar Raj
# Roll Number: RU-26-02335
# Unit: 1
# Question Number: 1.3 - Immutable Student Gradebook Analytics

PASS_MARK = 40
SUBJECTS = 4


def get_int(prompt, low, high):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("  Please enter a whole number.")
            continue
        if low <= value <= high:
            return value
        print(f"  Value must be between {low} and {high}.")


def letter_grade(pct):
    if pct >= 90:
        return "A"
    if pct >= 75:
        return "B"
    if pct >= 60:
        return "C"
    if pct >= PASS_MARK:
        return "D"
    return "F"


def main():
    n = get_int("Number of students: ", 1, 100)
    students = []
    for i in range(1, n + 1):
        print(f"\n--- Student {i} ---")
        roll_no = get_int("Roll no: ", 1, 10 ** 9)
        name = input("Name: ").strip()
        marks = tuple(get_int(f"Marks in subject {j + 1} (0-100): ", 0, 100)
                      for j in range(SUBJECTS))
        students.append((roll_no, name, marks))
    students = tuple(students)              # tuple of tuples: (roll, name, (m1..m4))

    results = []
    print("\n" + "=" * 70)
    print(f"{'Roll':<8}{'Name':<18}{'Total':>7}{'Percent':>10}{'Grade':>7}{'Status':>10}")
    print("=" * 70)
    for roll_no, name, (m1, m2, m3, m4) in students:     # tuple unpacking
        total = m1 + m2 + m3 + m4
        pct = total / (SUBJECTS * 100) * 100
        grade = letter_grade(pct)
        passed_all = all(m >= PASS_MARK for m in (m1, m2, m3, m4))
        results.append((roll_no, name, total, pct, grade, passed_all))
        print(f"{roll_no:<8}{name:<18}{total:>7}{pct:>9.2f}%{grade:>7}"
              f"{'Pass' if passed_all else 'Fail':>10}")

    topper = max(results, key=lambda r: r[3])
    lowest = min(results, key=lambda r: r[3])
    print("\nClass topper  : {1} ({3:.2f}%)".format(*topper))
    print("Lowest scorer : {1} ({3:.2f}%)".format(*lowest))

    print("\nSubject-wise averages:")
    for j in range(SUBJECTS):
        avg = sum(s[2][j] for s in students) / n
        print(f"  Subject {j + 1}: {avg:.2f}")

    print(f"\nStudents passing ALL subjects: {sum(1 for r in results if r[5])} of {n}")

    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
    print("\nRanked list (by percentage):")
    for rank, name in enumerate(ranked, start=1):
        print(f"  {rank}. {name}")
    print("\nRanked tuple:", ranked)


if __name__ == "__main__":
    main()
