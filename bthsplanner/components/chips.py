import reflex as rx


def chip(label, active, on_click) -> rx.Component:
    # pill toggle used by the plan credits and explore filters.
    # selected = blue (see style.css), no check icon so the pill never changes size
    return rx.el.button(
        label,
        on_click=on_click,
        class_name=rx.cond(active, "chip on", "chip"),
    )
