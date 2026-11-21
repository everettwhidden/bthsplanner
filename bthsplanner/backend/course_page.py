import re

from data.courses import COURSE_CATALOG, AP_COURSES, SUMMARIES

from .helpers import grade_badges, majors_for_course


def slugify(name: str) -> str:
    # "AP Physics C: Mechanics" -> "ap-physics-c-mechanics"
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


# url slug -> real course name, built once at startup
SLUG_TO_COURSE = {slugify(name): name for name in COURSE_CATALOG}


# every subject a course can have, in the order the explore filter lists them.
# a course's subject is set in data/courses/catalog.py
SUBJECTS = [
    "Math",
    "Science",
    "Engineering",
    "Computer Science",
    "English",
    "History & Social Science",
    "World Languages",
    "Law",
    "Business & Finance",
    "Art & Media",
    "Music & Theater",
    "Health & PE",
    "Other",
]


def course_subject(name: str) -> str:
    # anything missing or misspelled falls back to Other
    subject = COURSE_CATALOG.get(name, {}).get("subject", "Other")
    return subject if subject in SUBJECTS else "Other"


def course_meta(name: str) -> str:
    # "2 periods · Elective · AP" line used under related course names
    data = COURSE_CATALOG.get(name, {})
    periods = data.get("periods", 1)
    parts = ["1 period" if periods == 1 else f"{periods} periods"]
    parts.append("Elective" if data.get("is_elective") else "Non-elective")
    if name in AP_COURSES:
        parts.append("AP")
    return " · ".join(parts)


def course_page_data(name: str) -> dict:
    data = COURSE_CATALOG.get(name, {})
    subject = course_subject(name)
    sems = data.get("semesters", 2)
    return {
        "name": name,
        "slug": slugify(name),
        "summary": SUMMARIES.get(name, ""),
        "description": data.get("description", "No description available for this course yet."),
        "periods": str(data.get("periods", 1)),
        "semesters": "1 (half year)" if sems == 1 else f"{sems} (full year)",
        "credits": f"{float(data.get('credits', 1.0)):.1f}",
        "is_elective": data.get("is_elective", False),
        "is_ap": name in AP_COURSES,
        "grade_badges": grade_badges(
            data.get("is_elective", False),
            data.get("grades", []),
            data.get("available_grades", []),
        ),
        "majors": majors_for_course(name),
        "subject": subject,
    }


def related_courses(name: str, limit: int = 4) -> list[dict]:
    # rough similarity: same subject counts the most, then shared majors and grades
    subject = course_subject(name)
    majors = set(majors_for_course(name))
    data = COURSE_CATALOG.get(name, {})
    grades = set(grade_badges(data.get("is_elective", False), data.get("grades", []),
                              data.get("available_grades", [])))

    scored = []
    for other, odata in COURSE_CATALOG.items():
        if other == name or other == "Lunch":
            continue
        score = 0
        if course_subject(other) == subject:
            score += 5
        score += 2 * len(majors & set(majors_for_course(other)))
        other_grades = grade_badges(odata.get("is_elective", False), odata.get("grades", []),
                                    odata.get("available_grades", []))
        score += len(grades & set(other_grades))
        if (other in AP_COURSES) == (name in AP_COURSES):
            score += 1
        scored.append((score, other))

    scored.sort(key=lambda t: (-t[0], t[1]))
    results = []
    for _, other in scored[:limit]:
        results.append({
            "name": other,
            "slug": slugify(other),
            "summary": SUMMARIES.get(other, ""),
            "meta": course_meta(other),
        })
    return results
