import io
from datetime import date

import openpyxl
from fpdf import FPDF
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

YEARS = ["Freshman", "Sophomore", "Junior", "Senior"]

# the app's course colors (style.css), lightened for a white spreadsheet
APP_COLORS = {
    "english_color": (235, 192, 0),
    "history_color": (100, 12, 241),
    "science_color": (0, 171, 46),
    "math_color": (0, 121, 249),
    "lang_color": (233, 97, 0),
    "req": (210, 17, 91),
    "req_courses": (210, 17, 91),
    "elective": (0, 224, 236),
    "gym_lunch_color": (94, 94, 94),
}


def _fill_for(key: str) -> PatternFill:
    r, g, b = APP_COLORS.get(key, APP_COLORS["gym_lunch_color"])
    # 80% of the way to white so black text stays readable
    light = [round(c + (255 - c) * 0.8) for c in (r, g, b)]
    return PatternFill("solid", fgColor="".join(f"{c:02X}" for c in light))


HEADER_FILL = PatternFill("solid", fgColor="1F6F43")
HEADER_FONT = Font(bold=True, color="FFFFFF")
BOLD = Font(bold=True)


def _today() -> str:
    d = date.today()
    return f"{d.month}/{d.day}/{d.year}"


def _label(course: dict) -> str:
    # major courses get an asterisk, explained in a footnote
    return course["name"] + (" *" if course["type"] == "Major" else "")


# ---------------------------------------------------------------- excel

def build_plan_xlsx(data: dict) -> bytes:
    # data comes from PlannerState._export_data
    wb = openpyxl.Workbook()
    _plan_sheet(wb.active, data)
    _courses_sheet(wb.create_sheet("Courses"), data)
    buffer = io.BytesIO()
    wb.save(buffer)
    return buffer.getvalue()


def _plan_sheet(ws, data: dict):
    ws.title = "Plan"
    ws["A1"], ws["B1"] = "Major", data["major"]
    ws["A2"], ws["B2"] = "Pre-credits", ", ".join(data["pre_credits"]) or "None"
    ws["A1"].font = ws["A2"].font = BOLD

    # each year gets a course column and a pd column: B/C, D/E, F/G, H/I
    course_cols = {year: 2 + i * 2 for i, year in enumerate(YEARS)}
    total_col = 10

    # how the counts work, above the table so it gets read before anyone edits
    notes = [
        "Change a course or its periods, or add one in an empty row below the courses, and the counts update.",
        "One-semester classes count as 0.5 period.",
        "Each year's total rounds up, so one or two one-semester classes take a single period.",
    ]
    ws.cell(row=4, column=1, value="How the counts work").font = BOLD
    for i, text in enumerate(notes):
        ws.cell(row=5 + i, column=1, value=text)

    # two blank rows between the notes and the table
    header_row = 5 + len(notes) + 2
    ws.cell(row=header_row, column=1, value="")
    for year, col in course_cols.items():
        ws.cell(row=header_row, column=col, value=year)
        ws.cell(row=header_row, column=col + 1, value="Pds")
    ws.cell(row=header_row, column=total_col, value="Total")
    for col in range(1, total_col + 1):
        cell = ws.cell(row=header_row, column=col)
        cell.fill, cell.font = HEADER_FILL, HEADER_FONT

    first = header_row + 1
    longest = max(len(data["years"][y]) for y in YEARS)
    # a few empty rows under the courses so a counselor can add one and the counts still see it
    open_rows = 3
    last = first + longest - 1 + open_rows
    for year, col in course_cols.items():
        for i, course in enumerate(data["years"][year]):
            name = ws.cell(row=first + i, column=col, value=course["name"])
            name.fill = _fill_for(course["color"])
            ws.cell(row=first + i, column=col + 1, value=course["pd_cost"])

    # every count is a formula, so editing a course or a pd updates them.
    # periods round up because two semester classes (0.5 each) share one period
    summary = last + 2
    rows = [
        ("Courses", lambda c, p: f"=COUNTA({c}{first}:{c}{last})"),
        ("Periods", lambda c, p: f"=ROUNDUP(SUM({p}{first}:{p}{last}),0)"),
        ("APs", lambda c, p: f'=COUNTIF({c}{first}:{c}{last},"AP*")'),
    ]
    for offset, (label, formula) in enumerate(rows):
        r = summary + offset
        ws.cell(row=r, column=1, value=label).font = BOLD
        totals = []
        for col in course_cols.values():
            c, p = get_column_letter(col), get_column_letter(col + 1)
            ws.cell(row=r, column=col + 1, value=formula(c, p)).font = BOLD
            totals.append(f"{p}{r}")
        ws.cell(row=r, column=total_col, value=f"=SUM({','.join(totals)})").font = BOLD

    ws.column_dimensions["A"].width = 12
    for col in course_cols.values():
        ws.column_dimensions[get_column_letter(col)].width = 32
        ws.column_dimensions[get_column_letter(col + 1)].width = 6
        for r in range(first, last + 1):
            ws.cell(row=r, column=col + 1).alignment = Alignment(horizontal="center")
    ws.column_dimensions[get_column_letter(total_col)].width = 8
    ws.freeze_panes = ws.cell(row=first, column=2)
    _print_landscape(ws)


def _courses_sheet(ws, data: dict):
    headers = ["Year", "Course", "Subject", "Periods", "AP", "Length", "Type"]
    for col, label in enumerate(headers, start=1):
        cell = ws.cell(row=1, column=col, value=label)
        cell.fill, cell.font = HEADER_FILL, HEADER_FONT

    r = 2
    for year in YEARS:
        for c in data["years"][year]:
            values = [year, c["name"], c["subject"], c["periods"], "Yes" if c["ap"] else "No", c["length"], c["type"]]
            for col, value in enumerate(values, start=1):
                ws.cell(row=r, column=col, value=value)
            r += 1

    for col, width in enumerate([12, 38, 26, 9, 6, 14, 10], start=1):
        ws.column_dimensions[get_column_letter(col)].width = width
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:G{r - 1}"
    _print_landscape(ws)


def _print_landscape(ws):
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True


# ---------------------------------------------------------------- pdf

def build_plan_pdf(data: dict, layout: str = "table") -> bytes:
    # "table": one landscape grid, years side by side. "by_year": portrait, a list per year
    if layout == "by_year":
        pdf = FPDF(orientation="portrait", unit="pt", format="letter")
        pdf.set_auto_page_break(False)
        pdf.add_page()
        _draw_by_year(pdf, data)
    else:
        pdf = FPDF(orientation="landscape", unit="pt", format="letter")
        pdf.set_auto_page_break(False)
        pdf.add_page()
        _draw_table(pdf, data)
    return bytes(pdf.output())


def _fit(pdf: FPDF, text: str, width: float, size: float) -> str:
    # shrink a long course name a little, then cut it if it still won't fit
    pdf.set_font_size(size)
    while pdf.get_string_width(text) > width and size > 7:
        size -= 0.5
        pdf.set_font_size(size)
    while pdf.get_string_width(text) > width and len(text) > 4:
        text = text[:-4] + "..."
    return text


def _header(pdf: FPDF, title: str, x: float, y: float):
    pdf.set_text_color(0)
    pdf.set_font("Helvetica", "B", 15)
    pdf.set_xy(x, y)
    pdf.cell(0, 18, title)
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(70)
    pdf.set_xy(x, y + 20)
    pdf.cell(0, 12, f"Unofficial. Made with bthsplanner.com on {_today()}.")
    pdf.set_text_color(0)


def _field(pdf: FPDF, label: str, value: str, x: float, y: float, line_w: float):
    pdf.set_font("Helvetica", "", 10)
    pdf.set_xy(x, y)
    pdf.cell(pdf.get_string_width(label) + 4, 13, label)
    lx = x + pdf.get_string_width(label) + 6
    pdf.set_xy(lx, y)
    pdf.cell(line_w, 13, value)
    pdf.line(lx, y + 13, lx + line_w, y + 13)


def _note(pdf: FPDF, x: float, y: float, text: str):
    # small grey line right under the courses
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(70)
    pdf.set_xy(x, y)
    pdf.cell(0, 12, text)
    pdf.set_text_color(0)


def _sign_block(pdf: FPDF, x: float, y: float, width: float):
    notes_w = width * 0.58
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_xy(x, y + 22)
    pdf.cell(0, 13, "Counselor notes")
    pdf.set_line_width(0.6)
    for i in range(3):
        ly = y + 56 + i * 22
        pdf.line(x, ly, x + notes_w, ly)

    sx = x + notes_w + 30
    sw = width - notes_w - 30
    _field(pdf, "Counselor", "", sx, y + 64, sw - 60)
    _field(pdf, "Date", "", sx, y + 92, sw - 35)


def _footnote(data: dict) -> str:
    has_major = any(c["type"] == "Major" for y in YEARS for c in data["years"][y])
    parts = []
    if has_major:
        parts.append(f"* Required by the {data['major']} major.")
    parts.append(f"Total AP courses: {sum(data['ap_counts'].values())} (limit 3 per year).")
    return " ".join(parts)


def _draw_table(pdf: FPDF, data: dict):
    margin = 36
    page_w = pdf.w
    width = page_w - margin * 2

    _header(pdf, "Brooklyn Technical High School: Four-Year Course Plan", margin, margin)
    fx = page_w - margin - 250
    _field(pdf, "Student:", "", fx, margin, 190)
    _field(pdf, "Major:", data["major"], fx, margin + 18, 197)
    _field(pdf, "Pre-credits:", ", ".join(data["pre_credits"]) or "None", fx, margin + 36, 172)

    num_w, pd_w = 18, 26
    year_w = (width - num_w) / 4
    course_w = year_w - pd_w
    row_h = 16
    top = margin + 66

    pdf.set_line_width(0.6)
    pdf.set_draw_color(0)

    # year headers
    pdf.set_fill_color(232)
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_xy(margin, top)
    pdf.cell(num_w, 18, "", border=1, fill=True)
    for year in YEARS:
        pdf.cell(year_w, 18, " " + year, border=1, fill=True)

    # column labels
    pdf.set_font("Helvetica", "", 8.5)
    pdf.set_xy(margin, top + 18)
    pdf.cell(num_w, 14, "#", border=1, align="C")
    for _ in YEARS:
        pdf.cell(course_w, 14, " Course", border=1)
        pdf.cell(pd_w, 14, "Pd", border=1, align="C")

    # one row per slot, years side by side
    y = top + 32
    longest = max(len(data["years"][yr]) for yr in YEARS)
    for i in range(longest):
        pdf.set_xy(margin, y)
        pdf.set_font("Helvetica", "", 8.5)
        pdf.set_text_color(70)
        pdf.cell(num_w, row_h, str(i + 1), border=1, align="C")
        pdf.set_text_color(0)
        for year in YEARS:
            courses = data["years"][year]
            if i < len(courses):
                c = courses[i]
                pdf.set_font("Helvetica", "", 9)
                name = _fit(pdf, _label(c), course_w - 6, 9)
                pdf.cell(course_w, row_h, " " + name, border=1)
                pdf.set_font("Helvetica", "", 9)
                pdf.cell(pd_w, row_h, str(c["periods"]), border=1, align="C")
            else:
                pdf.cell(course_w, row_h, "", border=1)
                pdf.cell(pd_w, row_h, "", border=1)
        y += row_h

    # totals
    pdf.set_fill_color(242)
    pdf.set_font("Helvetica", "B", 9)
    for label, counts in (("Total periods", data["periods"]), ("AP courses", data["ap_counts"])):
        pdf.set_xy(margin, y)
        pdf.cell(num_w, row_h + 2, "", border=1, fill=True)
        for year in YEARS:
            pdf.cell(course_w, row_h + 2, " " + label, border=1, fill=True)
            pdf.cell(pd_w, row_h + 2, str(counts[year]), border=1, align="C", fill=True)
        y += row_h + 2

    _note(pdf, margin, y + 6, _footnote(data))
    _sign_block(pdf, margin, max(y + 30, pdf.h - margin - 130), width)


def _draw_by_year(pdf: FPDF, data: dict):
    margin = 44
    page_w = pdf.w
    width = page_w - margin * 2

    _header(pdf, "Four-Year Course Plan", margin, margin)

    y = margin + 42
    _field(pdf, "Student", "", margin, y, 150)
    pdf.set_font("Helvetica", "B", 10)
    x = margin + 210
    pdf.set_xy(x, y)
    pdf.cell(36, 13, "Major")
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(110, 13, data["major"])
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(62, 13, "Pre-credits")
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(0, 13, ", ".join(data["pre_credits"]) or "None")
    pdf.set_line_width(1.1)
    pdf.line(margin, y + 24, page_w - margin, y + 24)

    gap = 26
    block_w = (width - gap) / 2
    row_h = 14
    top = y + 40
    rows_tall = max(len(data["years"][yr]) for yr in YEARS)
    block_h = 22 + rows_tall * row_h + 18

    for i, year in enumerate(YEARS):
        bx = margin + (i % 2) * (block_w + gap)
        by = top + (i // 2) * block_h
        courses = data["years"][year]

        pdf.set_font("Helvetica", "B", 11)
        pdf.set_xy(bx, by)
        pdf.cell(block_w / 2, 15, year)
        pdf.set_font("Helvetica", "", 9)
        # periods last so the total sits right above the pd column
        summary = f"{data['ap_counts'][year]} AP  |  {data['periods'][year]} periods"
        pdf.set_xy(bx + block_w / 2, by)
        pdf.cell(block_w / 2, 15, summary, align="R")
        pdf.set_line_width(0.8)
        pdf.set_draw_color(0)
        pdf.line(bx, by + 18, bx + block_w, by + 18)

        ry = by + 20
        pdf.set_line_width(0.4)
        pdf.set_draw_color(200)
        for c in courses:
            pdf.set_font("Helvetica", "", 9)
            name = _fit(pdf, _label(c), block_w - 40, 9)
            pdf.set_xy(bx, ry)
            pdf.cell(block_w - 36, row_h, name)
            pdf.set_text_color(70)
            pdf.set_font("Helvetica", "", 9)
            pd = "1 pd" if c["periods"] == 1 else f"{c['periods']} pds"
            pdf.cell(36, row_h, pd, align="R")
            pdf.set_text_color(0)
            pdf.line(bx, ry + row_h, bx + block_w, ry + row_h)
            ry += row_h
        pdf.set_draw_color(0)

    end = top + 2 * block_h
    _note(pdf, margin, end - 10, _footnote(data))
    _sign_block(pdf, margin, max(end + 14, pdf.h - margin - 130), width)
