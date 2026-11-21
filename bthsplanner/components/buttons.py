import reflex as rx

from bthsplanner.backend import PlannerState, ExploreState


def toolbar_button(label, icon: str, on_click, class_name: str = "") -> rx.Component:
    # plain html button so radix doesn't fight the styling, look lives in style.css
    return rx.el.button(
        rx.icon(icon, size=16),
        # label hides on phones, see style.css
        rx.text.span(label, class_name="toolbar-label"),
        on_click=on_click,
        class_name="toolbar-btn icon-only-btn " + class_name,
    )


def export_button() -> rx.Component:
    return toolbar_button("Export to Excel", "file-down", PlannerState.export_to_excel)


def options_button() -> rx.Component:
    # opens/closes the plan sidebar, highlighted while it's open (see style.css)
    return toolbar_button("Options", "sliders-horizontal", PlannerState.toggle_sidebar, "sidebar-btn")


def filters_button() -> rx.Component:
    # count stays visible so people know filters are on with the panel closed.
    # the word "Filters" hides under 768px, see style.css
    count = ExploreState.active_filter_count
    return rx.el.button(
        rx.icon("funnel", size=16),
        rx.text.span("Filters", class_name="toolbar-label"),
        rx.cond(count > 0, rx.text.span("(" + count.to_string() + ")")),
        on_click=ExploreState.toggle_filters,
        class_name=rx.cond(count > 0, "toolbar-btn icon-only-btn sidebar-btn has-filters", "toolbar-btn icon-only-btn sidebar-btn"),
    )
