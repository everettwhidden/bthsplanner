import reflex as rx

import bthsplanner.theme as theme

LIMIT_COLOR = "#f87171"


def _stat(text, at_limit) -> rx.Component:
    return rx.text(text, color=rx.cond(at_limit, LIMIT_COLOR, theme.text_dim))


def year_stats(periods, ap_count) -> rx.Component:
    # one quiet line under the year heading, only turns red at a limit
    return rx.hstack(
        _stat(periods.to(str) + "/10 periods", periods >= 10),
        rx.text("·", color=theme.text_dim),
        _stat(ap_count.to(str) + "/3 APs", ap_count >= 3),
        spacing="2",
        white_space="nowrap",
        font_size="13px",
        font_weight="500",
        margin_bottom="10px",
    )
