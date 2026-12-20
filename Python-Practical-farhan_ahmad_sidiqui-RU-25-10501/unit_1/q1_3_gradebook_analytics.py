# Name: Farhan Ahmad Sidiqui
# Roll Number: RU-25-10501
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question: 1.3 - Immutable Student Gradebook Analytics

SUBJECTS = ("M1", "M2", "M3", "M4")
PASS_MARK = 40


def grade_for(pct):
    if pct >= 90:
        return "A"
    if pct >= 75:
        return "B"
    if pct >= 60:
        return "C"
    if pct >= 40:
        return "D"
    return "F"


def read_students():
    n = int(input("Number of students: "))
    students = ()
    for i in range(n):
        print(f"\n-- Student {i + 1} --")
        roll = int(input("Roll no: "))
        name = input("Name: ").strip()
        marks = tuple(float(input(f"Marks in {s} (0-100): ")) for s in SUBJECTS)
        students += ((roll, name, marks),)  # nested tuple of tuples
    return students


def analyse(students):
    results = ()
    for roll, name, marks in students:  # tuple unpacking
        total = sum(marks)
        pct = total / (len(marks) * 100) * 100
        results += ((roll, name, marks, total, pct, grade_for(pct)),)
    return results


def main():
    students = read_students()
    results = analyse(students)

    print("\n" + "=" * 66)
    print(f"{'Roll':<6}{'Name':<16}{'Total':>8}{'Percent':>10}{'Grade':>8}")
    print("=" * 66)
    for roll, name, marks, total, pct, grade in results:
        print(f"{roll:<6}{name:<16}{total:>8.1f}{pct:>9.2f}%{grade:>8}")

    topper = max(results, key=lambda r: r[4])
    lowest = min(results, key=lambda r: r[4])
    print(f"\nClass topper  : {topper[1]} ({topper[4]:.2f}%)")
    print(f"Lowest scorer : {lowest[1]} ({lowest[4]:.2f}%)")

    print("\nSubject-wise averages:")
    for idx, subject in enumerate(SUBJECTS):
        avg = sum(r[2][idx] for r in results) / len(results)
        print(f"  {subject}: {avg:.2f}")

    passed_all = sum(1 for r in results if all(m >= PASS_MARK for m in r[2]))
    print(f"\nStudents passing all subjects (>= {PASS_MARK}): {passed_all}")

    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[4], reverse=True))
    print(f"Ranked names (by percentage): {ranked}")


if __name__ == "__main__":
    main()
