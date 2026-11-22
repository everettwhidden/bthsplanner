from data.courses import COURSE_CATALOG


WEIGHTS = {
    "field_weight": 10,
    "adjacent_weight": 5,
    "ap_bonus": {
        "high": {"field": 3, "adjacent": 2},
        "medium":  {"field": 2, "adjacent": 1},
        "low":  {"field": 1},
    },
}
    
            
def score(course : str, goals : dict) -> int:
    course_data = COURSE_CATALOG[course]
    total = 0

    if goals["field"] in course_data.get("fields", []):
        match = "field"
    elif goals["field"] in course_data.get("adjacent", []):
        match = "adjacent"
    else:
        match = None

    
    
    if match == "field":
        total += WEIGHTS["field_weight"]
    
    elif match == "adjacent":
        total += WEIGHTS["adjacent_weight"]
    
    if course.startswith("AP "):
        total += WEIGHTS["ap_bonus"][goals["ap_intensity"]].get(match, 0)
        
            
    return total


if __name__ == "__main__":
    goals = {
        
        "field" : "engineering",
        "target_courses" : ["AP Computer Science Applications", "AP Calculus BC"],
        "ap_intensity" : "high"
    }
    print(score("AP Physics C: Electricity & Magnetism", goals))