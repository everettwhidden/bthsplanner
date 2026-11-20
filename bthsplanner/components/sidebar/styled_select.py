import reflex as rx

import bthsplanner.theme as theme


required_courses_labels = ["Major Course", "Required Course"]


def styled_select(options: list[str], value: rx.Var, on_change: any, font: str = "15px", width: str = "130px", labels: list[str] | None = None) -> rx.Component:
    # labels lets the menu show different text than the stored value
    labels = labels or options
    return rx.select.root(
        rx.select.trigger(
            class_name="reflex-dropdown-select",
            style={
                "background_color": theme.lighter_aa_blue,
                "padding": "8px 12px !important",
                "border": f"1px solid {theme.border}",
                "box_shadow": "none",
                "border_radius": "0.5rem",
                "width": width,
                "font_weight": "500 !important",
                "background_image": "none !important",
                "font_size": f"{font} !important",
                "height": "auto",
            },
        ),
        rx.select.content(
            *[rx.select.item(label, value=opt) for opt, label in zip(options, labels)]
        ),
        value=value,
        on_change=on_change,
    )