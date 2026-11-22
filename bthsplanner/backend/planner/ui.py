import json
import reflex as rx
import time

from data.courses import COURSE_CATALOG

from ..constants import SIDEBAR_BREAKPOINT
from ..export import build_plan_xlsx


class UiMixin(rx.State, mixin=True):
    # plan page chrome: sidebar toggle, active tab, downloads, misc helpers.

    active_tab: str = "Plan"

    # "auto" = css decides from screen width, "open"/"closed" = user clicked the toggle
    sidebar_mode: str = "auto"

    def toggle_sidebar(self):
        if self.sidebar_mode == "auto":
            # backend doesn't know the screen size, so ask the browser first
            return rx.call_script("window.innerWidth", callback=type(self).toggle_sidebar_from_auto)
        self.sidebar_mode = "closed" if self.sidebar_mode == "open" else "open"

    def toggle_sidebar_from_auto(self, width: int):
        # auto looks closed on small screens and open on big ones, so flip what it looks like
        self.sidebar_mode = "open" if width <= SIDEBAR_BREAKPOINT else "closed"

    def change_tab(self, name: str):
        self.active_tab = name

    _last_dropdown_change: float = 0.0 

    @rx.var
    def current_page(self) -> str:
        return self.router.page.path

    def export_to_excel(self):
        years = ["Freshman", "Sophomore", "Junior", "Senior"]
        data = build_plan_xlsx(
            major=self.major,
            year_courses={y: sorted(self._courses_for_year(y)) for y in years},
            course_counts={
                "Freshman": self.freshman_course_count, "Sophomore": self.sophomore_course_count,
                "Junior": self.junior_course_count, "Senior": self.senior_course_count,
            },
            periods={
                "Freshman": self.freshman_periods, "Sophomore": self.sophomore_periods,
                "Junior": self.junior_periods, "Senior": self.senior_periods,
            },
            ap_counts={
                "Freshman": self.freshman_ap_count, "Sophomore": self.sophomore_ap_count,
                "Junior": self.junior_ap_count, "Senior": self.senior_ap_count,
            },
        )
        return rx.download(data=data, filename="brooklyn_tech_plan.xlsx")

    def export_plan_picture(self, file_format: str):
        # png or pdf. made in the browser from the plan grid, see assets/export.js
        return rx.call_script(f"exportPlan({json.dumps(file_format)}, {json.dumps(self.major)})")

    def mark_dropdown_change(self):
        # phones send a leftover click to whatever is under the dropdown after picking an option
        self._last_dropdown_change = time.time()

    @rx.var
    def dropdown_colors(self) -> dict[str, str]:
        return {name: data.get("color", "#1e2025") for name, data in COURSE_CATALOG.items()}
