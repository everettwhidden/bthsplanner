import reflex as rx
from bthsplanner.backend import PlannerState
import bthsplanner.theme as theme

def export_button():
    return rx.tooltip(
        rx.icon_button(
            rx.icon("file-down", size=20),
            on_click=PlannerState.export_to_excel,
            variant="ghost",
            color_scheme="gray",
            style={**theme.ICON_BTN_STYLE, "width": "23px", "height": "23px"},
        ),
        content="Export plan to Excel",
    )
        