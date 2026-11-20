from data.courses import MAJORS

MAJOR_NAMES = list(MAJORS.keys())


# senior gov courses that all behave the same way (econ gets added unless there's a conflict)
SENIOR_GOV_COURSES = ("AP US Government", "Participation in Government", "AP Comparative Government")

PHYSICS_MAJOR_SN_COURSES = ("AP Physics II", "AP Physics C: Mechanics", "AP Physics C: Electricity & Magnetism")

AP_LOTES = ["AP Chinese Language & Culture", "AP French Language & Culture", "AP German Language & Culture", "AP Italian Language & Culture"]

# sidebars start collapsed at or below this width. same number as the @media rule in style.css
SIDEBAR_BREAKPOINT = 600

FIELDS = ["cs", "engineering", "math", "physics", "bio_med", "business_finance", "humanities", "arts", "law"]