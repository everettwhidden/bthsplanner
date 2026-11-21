import reflex as rx

from .planner import UiMixin, ChoicesMixin, RulesMixin, CourseNavMixin, AddCourseMixin


class PlannerState(UiMixin, ChoicesMixin, RulesMixin, CourseNavMixin, AddCourseMixin, rx.State):
    # the actual state lives in backend/planner/, one file per area:
    #   ui.py          sidebar, tabs, excel export
    #   choices.py     major, dropdown picks, electives, and their change handlers
    #   rules.py       periods, AP counts, major courses, plan validity rules
    #   course_nav.py  getting to and from course pages
    #   add_course.py  the add course panel
    pass
