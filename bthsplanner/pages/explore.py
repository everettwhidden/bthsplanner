import reflex as rx
from data.courses import elective_color
import bthsplanner.theme as theme
from bthsplanner.backend import ExploreState, PlannerState
from bthsplanner.components import (
    navigation_layout,
    explore_sidebar,
    filters_button,
    sort_select,
)
def search_input(placeholder: str, size_class: str) -> rx.Component:
    return rx.input(
        # icon sits inside the bar, left of the text
        rx.input.slot(rx.icon("search", size=16, color=theme.text_dim)),
        placeholder=placeholder,
        on_change=ExploreState.set_explore_search_query,
        value=ExploreState.explore_search_query,
        flex="1",
        size="3",
        background_color=theme.lighter_aa_blue,
        class_name="search-bar " + size_class,   # border removed in style.css
    )


def meta_badge(content) -> rx.Component:
    # all card badges share one gray style
    return rx.badge(content, color_scheme="gray", variant="soft", radius="full")

def meta_text(content, color) -> rx.Component:
    # small detail text on the bottom line of a card
    return rx.text(content, font_size="13px", font_weight="500", color=color)


def course_card(course) -> rx.Component:
    return rx.box(
        rx.vstack(
            # title + description on top
            rx.vstack(
                rx.text(course["name"], size="4", weight="bold", color=theme.text, line_height="1.3"),
                rx.cond(
                    course["summary"] != "",
                    rx.text(course["summary"], size="2", color=theme.text_dim, line_height="1.5"),
                ),
                spacing="1",
                align_items="start",
                width="100%",
            ),
            # details pinned to the bottom: length, periods, elective
            rx.hstack(
                meta_text(
                    rx.cond(course["semesters"] == 1, "1 semester", "Full year"),
                    rx.cond(course["semesters"] == 1, theme.period_color, theme.text_dim),
                ),
                meta_text(
                    rx.cond(
                        course["periods"] == 1,
                        f"{course['periods']} period",
                        f"{course['periods']} periods",
                    ),
                    rx.cond(course["periods"] == 1, theme.text_dim, theme.period_color),
                ),
                rx.cond(
                    course["is_elective"],
                    meta_text("Elective", elective_color),
                ),
                spacing="4",
                align_items="center",
                wrap="wrap",
            ),
            justify="between",
            align_items="start",
            height="100%",
            width="100%",
        ),
        on_click=PlannerState.open_explore_course(course["name"]),
        class_name="explore-card",
        border=f"0.5px solid {theme.border}",
        border_radius="12px",
        padding="20px",
        height="165px",
        width="100%",
        overflow="hidden",
    )


@rx.page(route="/explore", title="BTHS Planner - Explore Courses", description="Explore all of the course offerings at Brooklyn Technical High School.", on_load=[PlannerState.change_tab("Explore"), PlannerState.reset_course_nav])
def explore_page() -> rx.Component:
    explore_main = rx.vstack(
        rx.heading("Explore Courses", font_size="25px", margin_bottom="8px", color=theme.text, class_name="page-title"),   # phones only, see style.css
        # toolbar: filters toggle next to the search bar
        rx.hstack(
            filters_button(),
            # two copies with different placeholders, style.css shows one.
            # both use the same state so typing carries over if the screen resizes
            search_input("Search titles, descriptions or keywords...", "search-full"),
            search_input("Search", "search-short"),
            sort_select(),
            align_items="center",
            spacing="3",
            width="100%",
            max_width="900px",
            class_name="explore-toolbar",
            margin_top="12px",
            margin_bottom="10px",
        ),

        rx.text(
            "Showing " + ExploreState.explore_catalog_count.to_string()
            + " of " + ExploreState.explore_total_count.to_string() + " courses",
            color=theme.text,
            size="3",
        ),

        # nothing matches the search + filters
        rx.cond(
            ExploreState.explore_catalog_count == 0,
            rx.vstack(
                rx.text("No courses found"),
                rx.text("Maybe try removing a filter?"),
                align_items="center",
                spacing="1",
                width="100%",
                padding_y="48px",
                color=theme.text_dim,
                font_size="16px",
                font_weight="400",
            ),
        ),

        
        rx.box(
            rx.foreach(ExploreState.explore_catalog, course_card),
            # grid columns are in style.css so phones can drop to one column
            class_name="explore-grid",
            width="100%",
        ),
        rx.text(
            "All course information and data is found through online sources or from personal knowledge. Please contact your guidance counselor if you are unsure about any course data. Additionally, AI was used to summarize each course and create its description. Because AI can make mistakes, some descriptions may be incorrect or inaccurate. ",
            rx.text.span(
                "If you notice any mistakes, please contact us directly ",
                rx.link(
                    "using this form.",
                    href="https://docs.google.com/forms/d/e/1FAIpQLSebmbV4Ce9doWAPPl86DheyuMYkaYKGf_dxDp0k2z1sfz0BSQ/viewform?usp=header",
                    is_external=True,
                    color=theme.text_dim,
                    text_decoration="underline",
                ),
                weight="bold",
            ),
            color=theme.text_dim,
            size="1",
            text_align="left",
            width="100%",
            max_width="600px",
            margin_x="0px",
            margin_top="16px",
        ),
        
        align_items="start",
        width="100%"
    )
    explore_content = rx.hstack(
        explore_sidebar(),
        rx.box(
            explore_main,
            flex="1",
            class_name="explore-main",   # min width set in style.css
            padding_x=rx.breakpoints(initial="16px", sm="32px"),
            padding_top="20px",       # gap between nav bar and the heading
            padding_bottom="32px",
        ),
        align="start",
        spacing="0",
        width="100%",
        margin="0",
        overflow_x="clip",   # hide the pushed-off part without breaking the sticky sidebar
    )
    return navigation_layout(explore_content, full_width = True)