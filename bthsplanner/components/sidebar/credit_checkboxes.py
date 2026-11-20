import reflex as rx

import bthsplanner.theme as theme
from data.courses import language_opts
from bthsplanner.backend import PlannerState
from .styled_select import styled_select


def credit_chip(key: str, label=None) -> rx.Component:
    # tap to toggle a middle school credit, blue when on (see style.css)
    has_credit = PlannerState.pre_credits[key]
    return rx.el.button(
        rx.cond(has_credit, rx.icon("check", size=14)),
        rx.text.span(label if label is not None else key),
        on_click=PlannerState.toggle_pre_credit(key, ~has_credit),
        class_name=rx.cond(has_credit, "credit-chip on", "credit-chip"),
    )


def language_select() -> rx.Component:
    # picks the language, the chip below says whether level I is already done.
    # stored values are "Spanish I" etc, the menu just drops the " I"
    return styled_select(
        language_opts,
        PlannerState.pre_language,
        PlannerState.change_pre_language,
        "14px",
        "100%",
        labels=[opt.removesuffix(" I") for opt in language_opts],
    )


def credit_chips() -> rx.Component:
    return rx.flex(
        credit_chip("Algebra I"),
        credit_chip("Geometry"),
        credit_chip("US History"),
        credit_chip("Biology/Living Environment", "Biology"),
        # follows the language picked above
        credit_chip("Language", PlannerState.pre_language),
        wrap="wrap",
        gap="8px",
        width="100%",
    )
