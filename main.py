"""
University Schedule Generator using Greedy Set Cover Algorithm
"""

from typing import Set, List, Optional


class Teacher:
    """Клас Викладача з атрибутами та множиною предметів, які він може викладати."""

    def __init__(
        self,
        first_name: str,
        last_name: str,
        age: int,
        email: str,
        can_teach_subjects: Set[str],
    ):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = can_teach_subjects
        self.assigned_subjects = set()

    def __repr__(self) -> str:
        """Представлення об'єкта для налагодження."""
        return f"Teacher({self.last_name}, {self.age}, subjects: {self.can_teach_subjects})"


def create_schedule(subjects: Set[str], teachers: List[Teacher]) -> List[Teacher]:
    """
    Складає розклад занять за допомогою жадібного алгоритму покриття множини.

    Args:
        subjects: Множина предметів, які потрібно покрити.
        teachers: Список доступних викладачів.

    Returns:
        Список викладачів із призначеними предметами або порожній список,
        якщо неможливо покрити всі предмети.
    """
    uncovered_subjects = subjects.copy()
    schedule: List[Teacher] = []
    used_teachers: Set[Teacher] = set()

    while uncovered_subjects:
        best_teacher: Optional[Teacher] = None
        best_coverage: Set[str] = set()

        for teacher in teachers:
            if teacher in used_teachers:
                continue

            coverage = teacher.can_teach_subjects & uncovered_subjects

            if not coverage:
                continue

            if (
                not best_teacher
                or len(coverage) > len(best_coverage)
                or (
                    len(coverage) == len(best_coverage)
                    and teacher.age < best_teacher.age
                )
            ):
                best_teacher = teacher
                best_coverage = coverage

        if not best_teacher:
            for t in schedule:
                t.assigned_subjects = set()
            return []

        best_teacher.assigned_subjects = best_coverage
        schedule.append(best_teacher)
        used_teachers.add(best_teacher)

        uncovered_subjects -= best_coverage

    return schedule


if __name__ == "__main__":
    subjects = {"Математика", "Фізика", "Хімія", "Інформатика", "Біологія"}

    teachers = [
        Teacher(
            "Олександр",
            "Іваненко",
            45,
            "o.ivanenko@example.com",
            {"Математика", "Фізика"},
        ),
        Teacher("Марія", "Петренко", 38, "m.petrenko@example.com", {"Хімія"}),
        Teacher(
            "Сергій",
            "Коваленко",
            50,
            "s.kovalenko@example.com",
            {"Інформатика", "Математика"},
        ),
        Teacher(
            "Наталія", "Шевченко", 29, "n.shevchenko@example.com", {"Біологія", "Хімія"}
        ),
        Teacher(
            "Дмитро",
            "Бондаренко",
            35,
            "d.bondarenko@example.com",
            {"Фізика", "Інформатика"},
        ),
        Teacher("Олена", "Гриценко", 42, "o.grytsenko@example.com", {"Біологія"}),
    ]

    schedule = create_schedule(subjects, teachers)

    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(
                f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}"
            )
            print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
