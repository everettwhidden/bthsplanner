import reflex as rx

from data.courses import MAJORS, double_alternates

from ..helpers import build_partner_map, next_lang_level


class ChoicesMixin(rx.State, mixin=True):
    # the student's picks: major, every dropdown, electives, and the handlers that change them.

    pre_credits: dict[str, bool] = {
        "Algebra I": False,
        "Geometry": False,
        "US History" : False,
        "Biology/Living Environment" : False,
    }

    partner_map: dict[str, str] =build_partner_map(double_alternates)

    def toggle_pre_credit(self, credit: str, checked: bool):
        snapshot = self._export_progress_dict()
        self.pre_credits[credit] = checked
        if credit == "Geometry":
            if checked:
        
                self.j_math = "AP Calculus BC"
                self.sn_math = "Multivariable Calculus"
            else:
                self.j_math = "Pre-Calculus"
                self.sn_math = "AP Calculus BC"
        if credit == "US History":
            if checked:
                if self.major == "Finance":
                    self.j_his = "Participation in Government"
                else:
                    self.j_his = "Economics"
                    
            elif self.j_his == "Economics":
                self.j_his = "Regents US History"
            elif self.j_his == "Participation in Government":
                self.j_his = "Regents US History"
            else:
                self.j_his = "Regents US History"
        if credit == "Language":
            if checked:
                self.f_lang = next_lang_level(self.pre_language)
            else:
                self.f_lang = self.pre_language
            self.sync_so_eng_for_language()
        if credit in ("Biology/Living Environment", "Algebra I"):
            self.sync_f_sci()
        self._enforce_ap_limits()
        self._evict_duplicates()
        if not self._enforce_period_limits():
            self._import_progress_dict(snapshot)

    pre_language: str = "Spanish I"

    def change_pre_language(self, val: str):
        self.pre_language = val
        if self.pre_credits.get("Language", False):
            self.f_lang = next_lang_level(val)
        else:
            self.f_lang = val

    def sync_f_sci(self):
        has_bio = self.pre_credits.get("Biology/Living Environment", False)
        
        if not has_bio:
            self.f_sci = "Regents Biology"
        else:
            self.f_sci = "Regents Physics"

    def _default_j_his(self) -> str:
        # what junior history should default to, based on the US History credit
        if not self.pre_credits.get("US History", False):
            return "Regents US History"
        if self.major == "Finance" or self.has_econ_gov_conflict:
            return "Participation in Government"
        return "Economics"

    def _default_f_sci(self) -> str:
        if not self.pre_credits.get("Biology/Living Environment", False):
            return "Regents Biology"
        else:
            return self.f_sci

    def sync_so_eng_for_language(self):
        if self.sophomore_ap_count > 3 and self.so_eng == "AP Capstone Seminar":
            self.so_eng = "English 10"

    #initial courses and major
    major: str = "Aerospace Engineering"

    f_hist: str = "Pre-AP World History"

    f_sci: str = "Regents Biology"

    f_math: str = "Geometry"

    f_lang: str = "Spanish I"

    so_eng: str = "English 10"

    so_hist: str = "AP European History"

    j_eng: str = "English 11"

    j_his: str = "Regents US History"

    j_phys: str = "Regents Physics"

    j_math: str = "Pre-Calculus"

    sn_math: str = "AP Calculus BC"

    sn_math_active: bool = True

    sn_eng: str = "Creative Writing"

    sn_his: str = "Participation in Government"

    sn_ec: str = "Economics"

    sn_gov: str = "Participation in Government"

    # elective tracking lists 
    freshman_electives: list[str] = []

    sophomore_electives: list[str] = []

    junior_electives: list[str] = []   

    senior_electives: list[str] = []   

    # import/export data functions

    def _export_progress_dict(self) -> dict:
        return {
            "major": self.major,
            "f_hist": self.f_hist, "f_sci": self.f_sci, "f_math": self.f_math, "f_lang": self.f_lang,
            "so_eng": self.so_eng, "so_hist": self.so_hist,
            "j_eng": self.j_eng, "j_his": self.j_his, "j_phys": self.j_phys, "j_math": self.j_math,
            "sn_eng": self.sn_eng, "sn_his": self.sn_his, "sn_ec": self.sn_ec, "sn_gov": self.sn_gov, "sn_math": self.sn_math,
            "freshman_electives": list(self.freshman_electives),
            "sophomore_electives": list(self.sophomore_electives),
            "junior_electives": list(self.junior_electives),
            "senior_electives": list(self.senior_electives),
        }

    def _import_progress_dict(self, data: dict):
        self.major = data.get("major", self.major)
        self.f_hist = data.get("f_hist", self.f_hist)
        self.f_sci = data.get("f_sci", self.f_sci)
        self.f_math = data.get("f_math", self.f_math)
        self.f_lang = data.get("f_lang", self.f_lang)
        self.so_eng = data.get("so_eng", self.so_eng)
        self.so_hist = data.get("so_hist", self.so_hist)
        self.j_eng = data.get("j_eng", self.j_eng)
        self.j_his = data.get("j_his", self.j_his)
        self.j_phys = data.get("j_phys", self.j_phys)
        self.j_math = data.get("j_math", self.j_math)
        self.sn_eng = data.get("sn_eng", self.sn_eng)
        self.sn_his = data.get("sn_his", self.sn_his)
        self.sn_ec = data.get("sn_ec", self.sn_ec)
        self.sn_gov = data.get("sn_gov", self.sn_gov)
        self.sn_math = data.get("sn_math", self.sn_math)
        self.freshman_electives = data.get("freshman_electives", [])
        self.sophomore_electives = data.get("sophomore_electives", [])
        self.junior_electives = data.get("junior_electives", [])
        self.senior_electives = data.get("senior_electives", [])

    def change_major(self, val: str):
        self.major = val
        #reset junior and senior courses
        self.j_eng = "English 11"
        self.j_his = self._default_j_his() 
        self.j_phys = "Regents Physics"
        self.j_math = self.j_math if self.math_is_accelerated else "Pre-Calculus"
        self.sn_eng = "Creative Writing"
        self.sn_his = "Participation in Government" if self.major != "Law & Society" else "Economics"
        self.sn_ec = "Economics"
        self.sn_gov = "Participation in Government"
        self.junior_electives = []
        self.senior_electives = []
        self.sn_math = "Multivariable Calculus" if self.math_is_accelerated else "AP Calculus BC"

    def change_f_hist(self, val: str):
        snapshot = self._export_progress_dict()
        self.f_hist = val
        self._evict_duplicates()
        if not self._enforce_period_limits():
            self._import_progress_dict(snapshot)

    def change_f_sci(self, val: str):
        snapshot = self._export_progress_dict()
        self.f_sci = val
        self._evict_duplicates()
        if not self._enforce_period_limits():
            self._import_progress_dict(snapshot)

    def change_f_math(self, val: str):
        snapshot = self._export_progress_dict()
        self.f_math = val
        self._enforce_ap_limits()
        self._evict_duplicates()
        self.j_math = "AP Calculus BC"
        if not self._enforce_period_limits():
            self._import_progress_dict(snapshot)

    def change_f_lang(self, val: str):
        snapshot = self._export_progress_dict()
        self.f_lang = val
        self._evict_duplicates()
        if not self._enforce_period_limits():
            self._import_progress_dict(snapshot)

    def change_so_eng(self, val: str):
        snapshot = self._export_progress_dict()
        self.so_eng = val
        if val == "AP Capstone Seminar":
    
            if self.senior_ap_count < 3:
                self.sn_eng = "AP Capstone Research"
                if not self._enforce_period_limits():
                    self._import_progress_dict(snapshot)
        else:
            self.sn_eng = "Creative Writing"
            if not self._enforce_period_limits():
                self._import_progress_dict(snapshot)

    def change_so_hist(self, val: str):
        snapshot = self._export_progress_dict()
        self.so_hist = val
        self._evict_duplicates()
        if not self._enforce_period_limits():
            self._import_progress_dict(snapshot)

    def change_j_his(self, val: str):
        snapshot = self._export_progress_dict()
        prev = self.j_his
        self.j_his = val
        prev_needed_senior_econ = prev in ("Economics", "None (free period, econ senior year)")
        prev_needed_senior_gov = prev in ("Participation in Government", "None (free period, gov senior year)")
        if val == "None (free period, econ senior year)" or (prev_needed_senior_econ and val != "Economics"):
            self.sn_his = "Economics"
            if "AP Macroeconomics with Government" in self.senior_electives:
                self.senior_electives.remove("AP Macroeconomics with Government")
        if val == "None (free period, gov senior year)" or (prev_needed_senior_gov and val != "Participation in Government"):
            self.sn_his = "Participation in Government" 
            
            if "AP US Government" in self.senior_electives:
                self.senior_electives.remove("AP US Government")
            if "AP Comparative Government" in self.senior_electives:
                self.senior_electives.remove("AP Comparative Government")

        self._evict_duplicates()
        if not self._enforce_period_limits():
            self._import_progress_dict(snapshot)
            if not self._enforce_period_limits():
                self._import_progress_dict(snapshot)

    def change_j_phys(self, val: str):
        snapshot = self._export_progress_dict()
        self.j_phys = val
        self._enforce_ap_limits()
        self._evict_duplicates()
        if not self._enforce_period_limits():
            self._import_progress_dict(snapshot)

    def change_j_math(self, val: str):
        snapshot = self._export_progress_dict()
        self.j_math = val
        if val == "AP Calculus BC":
            self.sn_math = "Multivariable Calculus"
        if val == "Pre-Calculus":
            self.sn_math = "AP Calculus BC"
        self._enforce_ap_limits()
        self._evict_duplicates()
        if not self._enforce_period_limits():
            self._import_progress_dict(snapshot)

    def change_sn_math(self, val: str):
        snapshot = self._export_progress_dict()
        self.sn_math = val
        self._evict_duplicates()
        if not self._enforce_period_limits():
            self._import_progress_dict(snapshot)
        if val in self.senior_electives:
            self.senior_electives.remove(val)

    def toggle_sn_math(self):
        self.sn_math_active = not self.sn_math_active

    #for physcs majors physics II and or Physics c e and m
    selected_senior_physics: set[str] = {"AP Physics C: Electricity & Magnetism"}

    # which C course the dropdown is on (mechanics or E&M)
    sn_phys_c: str = "AP Physics C: Electricity & Magnetism"

    def toggle_senior_physics(self, course_name: str):
        #makes sure physics majors keep atleast one
        if course_name in self.selected_senior_physics:
            if len(self.selected_senior_physics) > 1:
                self.selected_senior_physics.remove(course_name)
        else:
            self.selected_senior_physics.add(course_name)
            if self.senior_periods > 10 or self.senior_ap_count > 3:
                other = [c for c in self.selected_senior_physics if c != course_name]
                for c in other:
                    self.selected_senior_physics.remove(c)

    def change_sn_phys_c(self, new_course: str):
        old_course = self.sn_phys_c
        if old_course in self.selected_senior_physics:
            self.selected_senior_physics.remove(old_course)
            self.selected_senior_physics.add(new_course)
            if self.senior_periods > 10:
                # too many periods, undo the swap
                self.selected_senior_physics.remove(new_course)
                self.selected_senior_physics.add(old_course)
                return
        self.sn_phys_c = new_course

    def change_j_eng(self, val: str):
        snapshot = self._export_progress_dict()
        self.j_eng = val
        self._evict_duplicates()
        if not self._enforce_period_limits():
            self._import_progress_dict(snapshot)

    def change_sn_eng(self, val: str):
        snapshot = self._export_progress_dict()
        self.sn_eng = val
        self._evict_duplicates()
        if not self._enforce_period_limits():
            self._import_progress_dict(snapshot)

    def change_sn_his(self, val: str):
        snapshot = self._export_progress_dict()
        self.sn_his = val
        if val == "None (free period, econ junior year)":
            self.j_his = "Economics"
        if val == "None (free period, gov junior year)":
            self.j_his = "Participation in Government"
        self._evict_duplicates()
        if not self._enforce_period_limits():
            self._import_progress_dict(snapshot)

    def change_sn_ec(self, val: str):
        snapshot = self._export_progress_dict()
        self.sn_ec = val
        self._evict_duplicates()
        if not self._enforce_period_limits():
            self._import_progress_dict(snapshot)

    def change_sn_gov(self, val: str):
        snapshot = self._export_progress_dict()
        self.sn_gov = val
        self._evict_duplicates()
        if not self._enforce_period_limits():
            self._import_progress_dict(snapshot)

    def add_course(self, course_name: str, target_year: str):
        if target_year == "Freshman" and course_name not in self.freshman_electives:
            self.freshman_electives.append(course_name)
        elif target_year == "Sophomore" and course_name not in self.sophomore_electives:
            self.sophomore_electives.append(course_name)
        elif target_year == "Junior" and course_name not in self.junior_electives:
            self.junior_electives.append(course_name)
        elif target_year == "Senior" and course_name not in self.senior_electives:
            self.senior_electives.append(course_name)
        self._evict_duplicates()

    def delete_course(self, course_name: str, target_year: str):
        junior_reqs = MAJORS[self.major].get("Junior", [])
        senior_reqs = MAJORS[self.major].get("Senior", [])
        
        if course_name in junior_reqs or course_name in senior_reqs:
            return rx.window_alert(f"Cannot delete {course_name}! This course is a core requirement for {self.major}.")
            
        if target_year == "Freshman" and course_name in self.freshman_electives:
            self.freshman_electives.remove(course_name)
        elif target_year == "Sophomore" and course_name in self.sophomore_electives:
            self.sophomore_electives.remove(course_name)
        elif target_year == "Junior" and course_name in self.junior_electives:
            self.junior_electives.remove(course_name)
        elif target_year == "Senior" and course_name in self.senior_electives:
            self.senior_electives.remove(course_name)
