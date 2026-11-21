import reflex as rx


import bthsplanner.theme as theme
from bthsplanner.backend import PlannerState
required_courses_labels = ["Major Course", "Required Course"]

def render_modal_course_row(course: dict, target_year: str) -> rx.Component:
    is_added = rx.cond(
        target_year == "Freshman",
        PlannerState.freshman_electives.contains(course["name"]),
        rx.cond(
            target_year == "Sophomore",
            PlannerState.sophomore_electives.contains(course["name"]),
            rx.cond(
                target_year == "Junior",
                PlannerState.junior_electives.contains(course["name"]),
                PlannerState.senior_electives.contains(course["name"])
            )
        )
    )
    
    return rx.box(
        rx.hstack(
            rx.box(
                rx.vstack(
                    
                    rx.text(course["name"], font_weight="700", font_size="16px", color=rx.cond(course["disabled"], "#52525b", theme.text,)), 
                    rx.text(
                        rx.cond(
                            course['periods'] == 1,
                            f"{course['periods']} period",
                            f"{course['periods']} periods"
                        ),
                        font_size = "14px", color = rx.cond(course["disabled"], "#52525b", theme.period_color), font_weight = "600", 
                        
                    
                        
                    ),
                    rx.text(course["summary"], font_size="14px", font_weight ="600px", color=rx.cond(course["disabled"], "#51515c", theme.text), max_lines=1, ),
                    align_items="start",
                    spacing = "1",
                ),
                on_click=lambda: PlannerState.open_course_details(course["name"]),
                style={"cursor": rx.cond(course["disabled"], "not-allowed", "pointer")}, 
                width="100%"
            ),
            rx.spacer(),
            rx.cond(
                course["disabled"],
                rx.button("No room", color_scheme="gray", size="2", variant="soft", style={"cursor": "not-allowed", "opacity": "0.5", "pointer_events": "none"}),
                rx.cond(
                    is_added,
                    rx.button("Delete", on_click=lambda: PlannerState.delete_course(course["name"], target_year), color_scheme="red", variant="soft", size="1", style={"cursor": "pointer"}),
                    rx.button("Add", on_click=lambda: PlannerState.add_course(course["name"], target_year), color_scheme="blue", size="1", style={"cursor": "pointer"})
                )
            ),
            align_items="center", width="100%",
            padding_right = "15px"
        ),
        border_bottom=f"1px solid {theme.border}", padding_y="10px", width="100%",
        opacity=rx.cond(course["disabled"], "0.5", "1.0")
    )

def course_search_modal(period_count: rx.Var, target_year: str) -> rx.Component:
    active_button = rx.dialog.trigger(
        rx.button(
            "Add Course",
            on_click=lambda: PlannerState.open_search_for_grade(target_year),
            width="100%", margin_top="0px",
            style={
                "background_color": "#2563eb1a", "color": "#60a5fa", 
                "font_weight": "600", "cursor": "pointer",
                "_hover": {"background_color": "#2563eb33"}
            }
        )
    )

    disabled_button = rx.button(
        "Schedule Full (10/10 Pds)",
        width="100%", margin_top="0px",
        style={
            "background_color": theme.illini_blue, "color": theme.text_dim, 
            "font_weight": "600", "cursor": "not-allowed",
            "opacity": "0.6",
            "font_size" : "14px"
        }
    )

    # open is controlled by state so the course details page can close it.
    # all four grades share is_search_open, so check the grade too
    return rx.dialog.root(
        rx.cond(
            period_count >= 10,
            disabled_button,
            active_button
        ),
        rx.dialog.content(
            rx.hstack(rx.dialog.title("Add Course", margin="0"), rx.spacer(), rx.dialog.close(rx.button("✕", variant="ghost", color_scheme="gray", style={"cursor": "pointer"})), width="100%"),
            rx.input(placeholder="Search courses...", on_change=PlannerState.set_search_query, margin_y="16px", width="100%", size="3"),
            rx.scroll_area(
                rx.vstack(
                    rx.foreach(PlannerState.filtered_catalog, lambda course: render_modal_course_row(course, target_year)),
                    width="100%", align_items="stretch"
                ),
                style={"max_height": "400px", "width": "calc(100% + 20px)"}
            ),
            style={"max_width": "500px", "background_color": theme.illini_blue, "border": f"1px solid {theme.border}", "padding": "20px"}
        ),
        open=PlannerState.is_search_open & (PlannerState.current_modal_grade == target_year),
        on_open_change=PlannerState.set_search_open,
    )