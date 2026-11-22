import reflex as rx

import bthsplanner.theme as theme
from bthsplanner.backend import PlannerState
from bthsplanner.backend.course_page import SUBJECTS
from .chips import chip
from .filters import checkbox_dropdown

YEARS = ["Freshman", "Sophomore", "Junior", "Senior"]


def open_slot(period_count: rx.Var, year: str) -> rx.Component:
    # bottom of each year column. shows how much room is left and opens the panel
    open_periods = 10 - period_count
    is_target = PlannerState.is_search_open & (PlannerState.current_modal_grade == year)
    return rx.cond(
        period_count >= 10,
        rx.box(
            rx.text("Schedule full", font_size="14px", font_weight="500"),
            class_name="open-slot full",
        ),
        rx.el.button(
            # two lines, the columns are too narrow for both on one
            rx.vstack(
                rx.hstack(
                    rx.icon("plus", size=16),
                    rx.text("Add course", font_size="14px", font_weight="600"),
                    spacing="1",
                    align_items="center",
                ),
                rx.text(
                    open_periods.to_string(),
                    rx.cond(open_periods == 1, " period open", " periods open"),
                    font_size="12px",
                    class_name="open-slot-count",
                ),
                spacing="0",
                align_items="start",
            ),
            on_click=PlannerState.open_search_for_grade(year),
            class_name=rx.cond(is_target, "open-slot active", "open-slot"),
        ),
    )


def _result_row(course: dict) -> rx.Component:
    meta = rx.text(
        course["periods"].to_string(),
        rx.cond(course["periods"] == 1, " period", " periods"),
        " · ",
        course["subject"],
        rx.cond(course["is_ap"], " · AP", ""),
        font_size="13px",
        color=theme.text_dim,
    )
    return rx.hstack(
        # clicking the text opens the course page, the button adds it
        rx.vstack(
            rx.text(course["name"], font_size="15px", font_weight="600", color=theme.text),
            meta,
            rx.text(course["summary"], font_size="13px", color=theme.text, max_lines=1),
            spacing="1",
            align_items="start",
            min_width="0",
            flex="1",
            cursor="pointer",
            on_click=PlannerState.open_course_details(course["name"]),
        ),
        rx.cond(
            course["disabled"],
            rx.text(course["reason"], font_size="12px", color=theme.text_dim, text_align="right", width="84px"),
            rx.el.button(
                rx.icon("plus", size=16),
                "Add",
                on_click=PlannerState.add_course_from_library(course["name"]),
                class_name="library-add-btn",
            ),
        ),
        spacing="3",
        align_items="center",
        width="100%",
        class_name=rx.cond(course["disabled"], "library-row dimmed", "library-row"),
    )


def _header() -> rx.Component:
    ap_count = PlannerState.library_ap_count
    return rx.vstack(
        rx.hstack(
            rx.text("Add courses", font_size="18px", font_weight="700", color=theme.text),
            rx.spacer(),
            rx.icon_button(
                rx.icon("x", size=18),
                id="library-close",
                on_click=PlannerState.close_library,
                variant="ghost",
                size="2",
                style=theme.ICON_BTN_STYLE,
                aria_label="Close",
            ),
            width="100%",
            align_items="center",
        ),
        rx.segmented_control.root(
            *[rx.segmented_control.item(y, value=y) for y in YEARS],
            value=PlannerState.current_modal_grade,
            on_change=PlannerState.set_library_year,
            size="1",
            width="100%",
            
            class_name="library-years",
        ),
        rx.text(
            PlannerState.library_periods_open.to_string(),
            rx.cond(PlannerState.library_periods_open == 1, " period open", " periods open"),
            " · ",
            ap_count.to_string(),
            " of 3 APs",
            font_size="13px",
            color=theme.text_dim,
        ),
        rx.input(
            rx.input.slot(rx.icon("search", size=16, color=theme.text_dim)),
            placeholder="Search courses...",
            value=PlannerState.search_query,
            on_change=PlannerState.set_search_query,
            width="100%",
            size="3",
            # page color so it still stands out from the panel without a border
            background_color=theme.illini_blue,
            class_name="search-bar library-search",   # same no border + blue glow as explore, see style.css
        ),
        rx.hstack(
            chip("Fits my schedule", PlannerState.library_fits_only, PlannerState.toggle_library_fits),
            rx.box(
                checkbox_dropdown(
                    SUBJECTS,
                    PlannerState.library_subjects,
                    PlannerState.toggle_library_subject,
                    "Subjects",
                    "Any subject",
                    class_name="library-subject",   # no border, see style.css
                ),
                flex="1",
            ),
            spacing="2",
            align_items="center",
            width="100%",
        ),
        spacing="3",
        width="100%",
        padding="16px 16px 12px",
        border_bottom=f"0.5px solid {theme.border}",
    )


def _results() -> rx.Component:
    show_hidden = rx.cond(
        PlannerState.library_hidden_count > 0,
        rx.el.button(
            "Show ",
            PlannerState.library_hidden_count.to_string(),
            " more that don't fit",
            on_click=PlannerState.toggle_library_fits,
            class_name="library-show-more",
        ),
    )
    return rx.box(
        rx.cond(
            PlannerState.library_results.length() > 0,
            rx.vstack(
                rx.foreach(PlannerState.library_results, _result_row),
                show_hidden,
                spacing="0",
                width="100%",
            ),
            rx.vstack(
                rx.text("No courses match", font_weight="600", color=theme.text),
                rx.text("Try a different search or subject.", font_size="13px", color=theme.text_dim),
                show_hidden,
                spacing="1",
                align_items="center",
                padding_top="32px",
                width="100%",
            ),
        ),
        flex="1",
        overflow_y="auto",
        class_name="library-results",   # sheet.js checks its scroll before dragging
        overscroll_behavior="contain",
        padding="4px 16px 16px",
    )


def add_course_panel() -> rx.Component:
    mode = rx.cond(PlannerState.is_search_open, "open", "closed")
    return rx.fragment(
        # phones only, dims the page behind the sheet (see style.css)
        rx.box(class_name="library-backdrop " + mode, on_click=PlannerState.close_library),
        rx.box(
            rx.box(class_name="library-grabber"),   # phones only
            rx.flex(
                _header(),
                _results(),
                direction="column",
                class_name="library-inner",   # fixed width so it doesn't rewrap while sliding
                height="100%",
            ),
            class_name="library-panel " + mode,
        ),
    )
