# Student Performance Analyzer
# Week 2 Project – Control Flow, Lists, Loops & Functions
# Author: Diksha Gaikwad

def grade_from_average(avg):
    """Return grade and remark based on average"""
    if avg >= 90:
        return "A", "Outstanding Performance 🌟"
    elif avg >= 80:
        return "B", "Great Job 👍"
    elif avg >= 70:
        return "C", "Good, keep practicing 🙂"
    elif avg >= 60:
        return "D", "Below Average, work harder ⚠️"
    else:
        return "F", "Fail, needs serious improvement ❌"


def input_valid_mark(subject):
    """Validate marks input between 0 and 100"""
    while True:
        try:
            mark = float(input(f"Enter {subject} marks (0-100): "))
            if 0 <= mark <= 100:
                return mark
            else:
                print("Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input! Please enter numeric value.")


def main():
    print("=" * 55)
    print("        STUDENT PERFORMANCE ANALYZER")
    print("=" * 55)

    # Get total students
    while True:
        try:
            total = int(input("Enter number of students: "))
            if total > 0:
                break
            else:
                print("Number must be greater than zero.")
        except ValueError:
            print("Please enter a valid integer.")

    names = []
    records = []   # stores marks, average, grade, remark

    # Data collection
    for i in range(total):
        print(f"\n--- Student {i + 1} ---")

        name = input("Student Name: ").strip()
        while not name:
            print("Name cannot be empty!")
            name = input("Student Name: ").strip()
        names.append(name)

        sub1 = input_valid_mark("Physics")
        sub2 = input_valid_mark("Chemistry")
        sub3 = input_valid_mark("Mathematics")

        avg = (sub1 + sub2 + sub3) / 3
        grade, remark = grade_from_average(avg)

        records.append({
            "marks": [sub1, sub2, sub3],
            "average": avg,
            "grade": grade,
            "remark": remark
        })

    # Display Results
    print("\n" + "=" * 70)
    print("                    STUDENT REPORT")
    print("=" * 70)
    print(f"{'Name':<18} | {'Average':>7} | {'Grade':^7} | Remark")
    print("-" * 70)

    for i in range(total):
        print(f"{names[i]:<18} | {records[i]['average']:>7.2f} | "
              f"{records[i]['grade']:^7} | {records[i]['remark']}")

    # Statistics
    averages = [r["average"] for r in records]
    highest = max(averages)
    lowest = min(averages)
    overall_avg = sum(averages) / len(averages)

    print("\n" + "=" * 70)
    print("                   CLASS SUMMARY")
    print("=" * 70)
    print(f"Total Students     : {total}")
    print(f"Class Average      : {overall_avg:.2f}")
    print(f"Highest Average    : {highest:.2f} ({names[averages.index(highest)]})")
    print(f"Lowest Average     : {lowest:.2f} ({names[averages.index(lowest)]})")

    print("\nProgram Completed Successfully ✔️")


if __name__ == "__main__":
    main()
