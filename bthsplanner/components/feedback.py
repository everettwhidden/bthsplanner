import reflex as rx

import bthsplanner.theme as theme
from bthsplanner.backend.constants import FEEDBACK_FORM_URL


def notice_an_issue(margin_top: str = "40px") -> rx.Component:
    # "looks inaccurate? suggest an edit" link to the feedback form, used on several pages
    return rx.hstack(
        rx.text("Looks inaccurate?", color=theme.text_dim, font_size="14px"),
        rx.link(
            rx.hstack(
                rx.text("Suggest an edit", font_size="14px", font_weight="600"),
                rx.icon("arrow-up-right", size=15),
                spacing="1",
                align_items="center",
            ),
            href=FEEDBACK_FORM_URL,
            is_external=True,
            # normal text color, blue + underline only on hover
            color=theme.text,
            underline="hover",
            _hover={"color": "var(--accent)"},
        ),
        spacing="2",
        align_items="center",
        margin_top=margin_top,
    )
