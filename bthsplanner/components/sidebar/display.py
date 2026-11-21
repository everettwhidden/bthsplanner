import reflex as rx

import bthsplanner.theme as theme
from data.courses import (
    MAJORS
)
from bthsplanner.backend import PlannerState

from .styled_select import styled_select
from .credit_checkboxes import credit_chips, language_select

required_courses_labels = ["Major Course", "Required Course"]

def sidebar_section_title(label: str) -> rx.Component:
    # small dim label, the controls are the focus
    return rx.text(label, font_weight="500", color=theme.text_dim, font_size="12px")


def sidebar_group(title: str, *children) -> rx.Component:
    # label + its control(s), tight together. groups get more space between them
    return rx.vstack(
        sidebar_section_title(title),
        *children,
        spacing="2",
        width="100%",
        align_items="start",
    )


def sidebar_backdrop(mode, on_close) -> rx.Component:
    # phones only: dims the page next to the open sidebar, tap it to close (see style.css).
    # sits before the sidebar so the "sidebar + main" css selectors still work
    return rx.box(class_name="sidebar-backdrop " + mode, on_click=on_close)


def plan_sidebar() -> rx.Component:
    return rx.fragment(
        sidebar_backdrop(PlannerState.sidebar_mode, PlannerState.toggle_sidebar),
        _plan_sidebar_panel(),
    )


def _plan_sidebar_panel() -> rx.Component:
    return rx.box(
        # content fades out when collapsed
        rx.box(
            rx.vstack(
                sidebar_group(
                    "Major",
                    styled_select(MAJORS, PlannerState.major, PlannerState.change_major, "14px", "100%"),
                    rx.link(
                        rx.hstack(
                            rx.text("View all majors"),
                            rx.icon("external-link", size=12),
                            spacing="1",
                            align_items="center",
                        ),
                        href="https://www.bths.edu/apps/pages/index.jsp?uREC_ID=222176&type=d&termREC_ID=&pREC_ID=1201473f",
                        is_external=True,
                        color=theme.text_dim,
                        font_size="12px",
                        underline="hover",
                    ),
                ),

                sidebar_group("Language", language_select()),

                sidebar_group(
                    "Already took in middle school",
                    credit_chips(),
                ),
                align_items="start",
                spacing="5",
                # fixed so it doesn't rewrap while sliding, full screen on phones
                class_name="plan-sidebar-inner",   # width set in style.css
                padding="16px",
            ),
            class_name="sidebar-content",   # fade in/out lives in style.css
            overflow_y="auto",
            overflow_x="hidden",
            width="100%",
            height="100%",
        ),
        # width lives in style.css so it can change per screen size.
        # ends up as "plan-sidebar auto" / "plan-sidebar open" / "plan-sidebar closed"
        class_name="plan-sidebar " + PlannerState.sidebar_mode,
        height=f"calc(100vh - {theme.NAV_HEIGHT})",
        position="sticky",
        top=theme.NAV_HEIGHT,
        align_self="flex-start",
        flex_shrink="0",
        overflow="hidden",
        background_color=theme.lighter_aa_blue,
        border_right=f"0.5px solid {theme.border}",
    )
