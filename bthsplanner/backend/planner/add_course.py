import reflex as rx

from ..catalog_search import search_electives


class AddCourseMixin(rx.State, mixin=True):
    # the add course panel on the plan page: search, filters, which year it adds to.

    #search and filter stuff

    search_query: str = ""             # Live search text string

    is_search_open: bool = False         # add course panel, which grade is in current_modal_grade

    _back_to_search: bool = False        # course page was opened from the add course panel, reopen it on the way back

    library_fits_only: bool = True       # add course panel only shows courses that fit the year

    library_subjects: list[str] = []

    current_modal_grade: str = "Junior"

    # --- Global Pop-up Event Actions ---
    def set_search_query(self, val: str):
        self.search_query = val

    def open_search_for_grade(self, grade_name: str):
        self.current_modal_grade = grade_name
        self.search_query = ""
        self.is_search_open = True
        return self._scroll_to_year(grade_name)

    def _scroll_to_year(self, grade_name: str):
        # the grid scrolls sideways on smaller screens, slide it so the year is visible.
        # only moves the grid left/right, never the page up/down. waits for the
        # panel to finish opening since that shrinks the grid
        return rx.call_script(
            "setTimeout(() => {"
            f" const col = document.getElementById('year-{grade_name.lower()}');"
            " const grid = col?.closest('.plan-grid-scroll');"
            " if (!grid) return;"
            " const c = col.getBoundingClientRect(), g = grid.getBoundingClientRect();"
            " if (c.left < g.left) grid.scrollBy({left: c.left - g.left - 8, behavior: 'smooth'});"
            " else if (c.right > g.right) grid.scrollBy({left: c.right - g.right + 8, behavior: 'smooth'});"
            "}, 200)"
        )

    def set_library_year(self, grade_name: str | list[str]):
        # year switcher inside the panel, keeps the search text.
        # radix types this as str | list[str], it's always a str for a single-pick control
        if isinstance(grade_name, list):
            grade_name = grade_name[0]
        self.current_modal_grade = grade_name
        return self._scroll_to_year(grade_name)

    def close_library(self):
        self.is_search_open = False

    def toggle_library_fits(self):
        self.library_fits_only = not self.library_fits_only

    def toggle_library_subject(self, subject: str):
        if subject in self.library_subjects:
            self.library_subjects.remove(subject)
        else:
            self.library_subjects.append(subject)

    def add_course_from_library(self, course_name: str):
        year = self.current_modal_grade
        problem = self.add_course(course_name, year)
        if problem:
            return problem
        # on phones the sheet covers the plan, so say where it went
        return rx.toast.success(f"Added to {year}", class_name="link-toast", duration=1800)
    
    def compute_filtered_catalog(self) -> list[dict]:
        grade = str(self.current_modal_grade).strip()
        years = ["Freshman", "Sophomore", "Junior", "Senior"]
        periods = {
            "Freshman": self.freshman_periods, "Sophomore": self.sophomore_periods,
            "Junior": self.junior_periods, "Senior": self.senior_periods,
        }
        ap_counts = {
            "Freshman": self.freshman_ap_count, "Sophomore": self.sophomore_ap_count,
            "Junior": self.junior_ap_count, "Senior": self.senior_ap_count,
        }
        # an unrecognized grade is treated as senior
        year = grade if grade in years else "Senior"
        return search_electives(
            query=self.search_query,
            grade=grade,
            major=self.major,
            language_base=self.language_base,
            lang_is_accelerated=self.lang_is_accelerated,
            chose_economics_jr=self.chose_economics_jr,
            took_ap_calc_bc_junior=self.took_ap_calc_bc_junior,
            courses_by_year={y: self._courses_for_year(y) for y in years},
            current_periods=periods[year],
            ap_count=ap_counts[year],
        )

   #login 

    @rx.var
    def filtered_catalog(self) -> list[dict]:
        return self.compute_filtered_catalog()

    @rx.var
    def filtered_catalog_count(self) -> int:
        return len(self.filtered_catalog)

    @rx.var
    def library_results(self) -> list[dict]:
        # filtered_catalog plus the panel's own filters
        results = self.filtered_catalog
        if self.library_subjects:
            results = [c for c in results if c["subject"] in self.library_subjects]
        if self.library_fits_only:
            results = [c for c in results if not c["disabled"]]
        return results

    @rx.var
    def library_hidden_count(self) -> int:
        # courses "fits my schedule" is hiding, so the panel can offer to show them
        if not self.library_fits_only:
            return 0
        results = self.filtered_catalog
        if self.library_subjects:
            results = [c for c in results if c["subject"] in self.library_subjects]
        return sum(1 for c in results if c["disabled"])

    @rx.var
    def library_periods_open(self) -> int:
        periods = {
            "Freshman": self.freshman_periods, "Sophomore": self.sophomore_periods,
            "Junior": self.junior_periods, "Senior": self.senior_periods,
        }
        return max(0, 10 - periods.get(self.current_modal_grade, 10))

    @rx.var
    def library_ap_count(self) -> int:
        counts = {
            "Freshman": self.freshman_ap_count, "Sophomore": self.sophomore_ap_count,
            "Junior": self.junior_ap_count, "Senior": self.senior_ap_count,
        }
        return counts.get(self.current_modal_grade, 0)
