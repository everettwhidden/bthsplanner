import reflex as rx
from data.courses import elective_color
import bthsplanner.theme as theme
from bthsplanner.backend import ExploreState, PlannerState
from bthsplanner.components import (
    navigation_layout,
    course_detail_modal,
    course_detail_panel,
    explore_sidebar,
    filters_button,
)
def meta_badge(content) -> rx.Component:
    # all card badges share one gray style
    return rx.badge(content, color_scheme="gray", variant="soft", radius="full")

@rx.page(route="/explore", title="BTHS Planner - Explore Courses", description="Explore all of the course offerings at Brooklyn Technical High School.", on_load=[PlannerState.change_tab("Explore"), PlannerState.close_course_details])
def explore_page() -> rx.Component:
    explore_main = rx.vstack(
        rx.heading("Explore Courses", font_size="30px", margin_bottom="8px", color=theme.text),
        # toolbar: filters toggle next to the search bar
        rx.hstack(
            filters_button(),
            rx.input(
                placeholder="Search titles, descriptions or keywords...",
                on_change=ExploreState.set_explore_search_query,
                value=ExploreState.explore_search_query,
                flex="1",
                size="3",
                background_color=theme.lighter_aa_blue,
                class_name="search-bar",   # border removed in style.css
            ),
            align_items="center",
            spacing="3",
            width="100%",
            max_width="800px",
            margin_top="12px",
            margin_bottom="10px",
        ),

        rx.text(
            "Showing " + ExploreState.explore_catalog_count.to_string()
            + " of " + ExploreState.explore_total_count.to_string() + " courses",
            color=theme.text,
            size="3",
        ),

        
        # Fixed Grid layout setup to ensure single search results maintain standard sizing instead of stretching
        rx.box(
            rx.foreach(
                ExploreState.explore_catalog,
                lambda course: rx.box(
                    rx.vstack(
                        rx.text(course["name"], size="4", weight="bold", color=theme.text, ),
                        rx.hstack(
                            rx.text(
                                rx.cond(course["semesters"] == 1, "1 semester", "2 semesters"), font_size="14px", color = rx.cond(course["semesters"] == 1, theme.period_color, theme.text_dim), font_weight = "500"
                            ),
                            rx.text(
                                rx.cond(
                                    course["periods"] == 1,
                                    f"{course['periods']} period",
                                    f"{course['periods']} periods",
                                ), font_size="14px", color = rx.cond(course["periods"] == 1, theme.text_dim, theme.period_color), font_weight = "500"
                            ),
        
                            rx.cond(
                                course["is_elective"],
                                rx.text("Elective", font_size="14px", color = elective_color, font_weight = "500"),),
                            
                            width="100%",
                            align_items="start",
                            spacing="4",
                            wrap="wrap",
                        ),
                        rx.cond(
                            course["summary"] != "",
                            rx.text(
                                course["summary"],
                                size="2",
                                color=theme.text,
                                font_weight="500",
                        
                            ),
                        ),
                        align_items="start",
                        spacing="2",
                        width="100%",
                    ),
                    on_click=PlannerState.open_explore_course(course["name"]),
                    class_name="explore-card",
                    border=f"0.5px solid {theme.border}",
                    border_radius="12px",
                    padding="24px",
                    padding_top = "15px",
                    height="165px",
                    width="100%",
                    overflow="hidden",
                )
            
            ),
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
        course_detail_modal(),   # 2+ columns
        course_detail_panel(),   # 1 column
        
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
            padding_y="32px",
        ),
        align="start",
        spacing="0",
        width="100%",
        margin="0",
        overflow_x="clip",   # hide the pushed-off part without breaking the sticky sidebar
    )
    return navigation_layout(explore_content, full_width = True)