import reflex as rx

import bthsplanner.theme as theme
from bthsplanner.backend import PlannerState
from bthsplanner.components import (
    navigation_layout,
)
from .content import HOW_IT_WORKS_SECTIONS

def how_it_works_section(section: dict) -> rx.Component:
    is_desc = section.get("desc", False)
    return rx.vstack(
        rx.heading(
            section["heading"],
            font_size="22px" if is_desc else "28px",
            color=theme.text,
            margin_bottom="8px",
        ),
        rx.text(section["body"], color=theme.text) if section["body"] else rx.fragment(),
        align_items="start",
        font_size = "20px",
        spacing="1",
        width="100%",
        white_space="pre-line",
        padding_left="20px" if is_desc else "0px",
        margin_bottom="20px",
    )


@rx.page(route="/help", title="BTHS Planner - Help", description="Learn about how BTHS Planner works.",on_load=PlannerState.change_tab("Help"))
def how_it_works_page() -> rx.Component:
    how_it_works_content = rx.vstack(
    

        *[how_it_works_section(section) for section in HOW_IT_WORKS_SECTIONS],

        align_items="start",
        width="100%",
        max_width="900px",
        padding_bottom="40px"
    )
    return navigation_layout(how_it_works_content)
