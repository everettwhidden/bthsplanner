import reflex as rx

import bthsplanner.theme as theme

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


def _download_option(label: str, detail: str, icon: str, on_click) -> rx.Component:
    return rx.dropdown_menu.item(
        rx.hstack(
            rx.icon(icon, size=16),
            rx.text(label),
            rx.spacer(),
            rx.text(detail, color=theme.text_dim, font_size="13px"),
            width="100%",
            align_items="center",
            spacing="2",
        ),
        on_click=on_click,
    )


def export_button() -> rx.Component:
    # download menu. excel and both pdfs are built on the server (export.py),
    # png is made in the browser (assets/export.js)
    return rx.dropdown_menu.root(
        rx.dropdown_menu.trigger(
            rx.el.button(
                rx.icon("file-down", size=16),
                rx.text.span("Download plan", class_name="toolbar-label"),   # hides on phones
                class_name="toolbar-btn icon-only-btn",
                aria_label="Download plan",
            ),
        ),
        rx.dropdown_menu.content(
            _download_option("Excel", ".xlsx", "sheet", PlannerState.export_to_excel),
            _download_option("PDF (table)", ".pdf", "file-text", PlannerState.export_pdf("table")),
            _download_option("PDF (by year)", ".pdf", "file-text", PlannerState.export_pdf("by_year")),
            _download_option("Image", ".png", "image", PlannerState.export_plan_picture("png")),
            align="end",
            min_width="200px",
            class_name="sort-menu",   # same look as the explore sort menu
        ),
    )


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
