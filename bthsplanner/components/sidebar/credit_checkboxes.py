import reflex as rx

import bthsplanner.theme as theme
from data.courses import (
    language_opts
)
from bthsplanner.backend import PlannerState
from .styled_select import styled_select

required_courses_labels = ["Major Course", "Required Course"]

def pre_credit_checkbox(label: str) -> rx.Component:
    return rx.hstack(
        rx.checkbox(
            checked=PlannerState.pre_credits[label],
            on_change=PlannerState.toggle_pre_credit(label),
        ),
        rx.text(label, color=theme.text, font_size="15px", font_weight="500"),
        align_items="center",
        spacing="2",
    )


def pre_language_checkbox() -> rx.Component:
    return rx.hstack(
        rx.checkbox(
            checked=PlannerState.pre_credits["Language"],
            on_change=PlannerState.toggle_pre_credit("Language"),
        ),
        rx.select.root(
            # ghost trigger with no padding so it reads like the other labels
            rx.select.trigger(
                variant="ghost",
                style={
                    "color": theme.text,
                    "font_size": "15px",
                    "font_weight": "500",
                    "padding": "0",
                    "margin": "0",
                    "height": "auto",
                    "min_height": "0",
                    "background": "transparent",
                    "box_shadow": "none",
                    "cursor": "pointer",
                    "gap": "6px",
                    "_hover": {"background": "transparent", "opacity": "0.8"},
                },
            ),
            rx.select.content(
                *[rx.select.item(opt, value=opt) for opt in language_opts],
            ),
            value=PlannerState.pre_language,
            on_change=PlannerState.change_pre_language,
        ),
        align_items="center",
        spacing="2",
    )