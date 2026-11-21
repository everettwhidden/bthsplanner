import reflex as rx

import bthsplanner.theme as theme
from bthsplanner.backend import PlannerState
from bthsplanner.components import (
    navigation_layout,
    plan_sidebar,
    course_detail_modal,
    course_detail_panel,
    export_button,
    options_button,
)
from .freshman import freshman_column
from .sophomore import sophomore_column
from .junior import junior_column
from .senior import senior_column



@rx.page(route="/plan", title="BTHS Planner - Plan Your Courses", description="Simulate and plan your 4-year high school course schedule at Brooklyn Technical High School.", on_load=[PlannerState.change_tab("Plan"), PlannerState.close_course_details])
def index() -> rx.Component:
    plan_content = rx.hstack(
        
        plan_sidebar(),
        rx.box(
            rx.vstack(
                rx.vstack(
                    rx.heading("Course Plan", font_size="25px", color=theme.text, class_name="page-title"),   # phones only, see style.css
                    # toolbar: sidebar toggle on the left, export on the right
                    rx.hstack(
                        options_button(),
                        rx.spacer(),
                        export_button(),
                        align_items="center",
                        width="100%",
                    ),
                    spacing="3",
                    width="100%",
                ),
                rx.cond(
                    PlannerState.major_note != "",
                    # quiet one-liner, it's a side note not a warning
                    rx.hstack(
                        rx.icon("info", size=14, flex_shrink="0"),
                        rx.text(PlannerState.major_note),
                        align_items="center",
                        spacing="2",
                        color=theme.text_dim,
                        font_size="13px",
                    ),
                ),
                # always 4 columns. once they hit their min width the grid
                # scrolls sideways instead of wrapping, see style.css
                rx.box(
                    rx.box(
                        freshman_column(),
                        sophomore_column(),
                        junior_column(),
                        senior_column(),
                        class_name="plan-grid",
                    ),
                    class_name="plan-grid-scroll",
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
                    class_name="plan-disclaimer",   # shrinks with the grid on phones
                ),
                course_detail_modal(),   # bigger screens
                course_detail_panel(),   # phones
                spacing="5",
                width="100%",
                align_items="stretch",
            ),
            # these belong on the box, not the vstack
            flex="1",
            class_name="plan-main",   # min width set in style.css
            padding_top="20px",       # gap between nav bar and the heading
            padding_bottom="32px",
            padding_x=rx.breakpoints(initial="16px", sm="32px"),
        ),
        align="start",
        spacing="0",
        width="100%",
        overflow_x="clip",   # hide the pushed-off part without breaking the sticky sidebar
    )
    return navigation_layout(plan_content, full_width=True)