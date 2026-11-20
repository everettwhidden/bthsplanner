from data.courses import COURSE_CATALOG


WEIGHTS = {
    "field_weight" : 10,
    "adjacent_weight" : 5,
    "ap_bonus" : 3
}
    
            
def score(course : str, goals : dict) -> int:
    course_data = COURSE_CATALOG[course]
    total = 0

    
    if goals["field"] in course_data.get("fields", []):
        total += WEIGHTS["field_weight"]
    elif goals["field"] in course_data.get("adjacent_fields", []):
        total += WEIGHTS["adjacent_weight"]
    if course.startswith("AP "):
        total += WEIGHTS["ap_bonus"]
    return total


if __name__ == "__main__":
    goals = {
        
        "field" : "engineering",
        "target_courses" : ["AP Computer Science Applications", "AP Calculus BC"],
        "ap_intensity" : "high"
    }
    print(score("AP Computer Science Applications", goals))