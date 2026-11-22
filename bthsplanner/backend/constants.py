from data.courses import MAJORS

MAJOR_NAMES = list(MAJORS.keys())

# senior gov courses that all behave the same way (econ gets added unless there's a conflict)
SENIOR_GOV_COURSES = ("AP US Government", "Participation in Government", "AP Comparative Government")

PHYSICS_MAJOR_SN_COURSES = ("AP Physics II", "AP Physics C: Mechanics", "AP Physics C: Electricity & Magnetism")



AP_LOTES = ["AP Chinese Language & Culture", "AP French Language & Culture", "AP German Language & Culture", "AP Italian Language & Culture"]

# sidebars start collapsed at or below this width. same number as the @media rule in style.css
SIDEBAR_BREAKPOINT = 600

# phone home page headline, one is picked at random on each visit. 
HERO_PHRASES = [
    "Plan your future",
    "No more guessing",
    "Made for Tech students",
    ""
]

# how many random courses the home page picks under "Discover a course".
# phones only show the first 6 (see .home-discover in style.css)
DISCOVER_COURSE_COUNT = 6

# catalog entries that aren't real classes, never shown under "Discover a course"
DISCOVER_SKIP = {"Lunch", "Physical Education"}

FIELDS = ["cs", "engineering", "math", "physics", "bio_med", "business_finance", "humanities", "arts", "law"]