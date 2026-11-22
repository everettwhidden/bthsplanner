import reflex as rx

import bthsplanner.theme as theme
from bthsplanner.backend import PlannerState
from bthsplanner.components import (
    navigation_layout,
)
from .content import HELP_SECTIONS

def help_section(section: dict) -> rx.Component:
    is_desc = section.get("desc", False)
    return rx.vstack(
        # font sizes live in style.css so they can shrink on phones
        rx.heading(
            section["heading"],
            color=theme.text,
            margin_bottom="8px",
            class_name="help-subheading" if is_desc else "help-heading",
        ),
        rx.text(section["body"], color=theme.text) if section["body"] else rx.fragment(),
        align_items="start",
        class_name="help-body",
        spacing="1",
        width="100%",
        white_space="pre-line",
        padding_left="20px" if is_desc else "0px",
        margin_bottom="20px",
    )


@rx.page(route="/help", title="BTHS Planner - Help", description="Learn about how BTHS Planner works.",on_load=PlannerState.change_tab("Help"))
def help_page() -> rx.Component:
    help_content = rx.vstack(
    

        *[help_section(section) for section in HELP_SECTIONS],
        align_items="start",
        width="100%",
        max_width="900px",
        padding_bottom="40px"
    )
    return navigation_layout(help_content)
