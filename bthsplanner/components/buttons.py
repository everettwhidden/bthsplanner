import reflex as rx

from bthsplanner.backend import PlannerState, ExploreState


def toolbar_button(label, icon: str, on_click, class_name: str = "") -> rx.Component:
    # plain html button so radix doesn't fight the styling, look lives in style.css
    return rx.el.button(
        rx.icon(icon, size=16),
        rx.text.span(label),
        on_click=on_click,
        class_name="toolbar-btn " + class_name,
    )


def export_button() -> rx.Component:
    return toolbar_button("Export to Excel", "file-down", PlannerState.export_to_excel)


def options_button() -> rx.Component:
    # opens/closes the plan sidebar, highlighted while it's open (see style.css)
    return toolbar_button("Options", "sliders-horizontal", PlannerState.toggle_sidebar, "sidebar-btn")


def filters_button() -> rx.Component:
    # shows the active filter count so people know filters are on with the panel closed
    count = ExploreState.active_filter_count
    label = rx.cond(count > 0, "Filters (" + count.to_string() + ")", "Filters")
    return toolbar_button(
        label,
        "funnel",
        ExploreState.toggle_filters,
        rx.cond(count > 0, "sidebar-btn has-filters", "sidebar-btn"),
    )
