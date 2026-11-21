import reflex as rx

import bthsplanner.theme as theme

from bthsplanner.backend import PlannerState

required_courses_labels = ["Major Course", "Required Course"]

# shared look for the icon buttons (theme toggle, menu)



def nav_link(label: str, href: str) -> rx.Component:
    # active tab comes from the current url, so there's nothing to flash
    is_active = PlannerState.router.page.path == href
    return rx.link(
        rx.box(
            rx.text(
                label,
                size="2",
                color="inherit",
                font_weight="600",
            ),
            color=rx.cond(is_active, theme.text, theme.text_dim),
            padding_x="10px",
            padding_y="8px",
            border_radius="6px",
            transition="background-color 0s ease, color 0s ease",
            _hover={"background_color": "rgba(128, 128, 128, 0.15)", "color": theme.text},
        ),
        href=href,
        text_decoration="none",
        border_bottom=rx.cond(is_active, "2px solid #3b82f6", "2px solid transparent"),
    )


def brand(text_size: str) -> rx.Component:
    # logo + name, text size is a param so mobile can use a smaller one
    return rx.tooltip(
        rx.link(
            rx.hstack(
                rx.image(
                    src="/header_logo.png",
                    width="35px",
                    height="35px",
                    object_fit="contain",
                    border_radius="4px",
                ),
                rx.text(
                    "BTHS Planner", size=text_size, weight="bold", color=theme.text,
                    white_space="nowrap",
                    transition="opacity 0s ease",
                    _hover={"opacity": "0.7"},
                ),
                spacing="3",
                align_items="center",
            ),
            href="/",
            style={
                "text_decoration": "none",
                "_hover": {"text_decoration": "none"},
            },
        ),
        content="Home",
    )


def theme_toggle() -> rx.Component:
    return rx.icon_button(
        rx.cond(
            rx.color_mode == "light",
            rx.icon("moon", size=20),
            rx.icon("sun", size=20),
        ),
        on_click=rx.toggle_color_mode,
        variant="ghost",
        color_scheme="gray",
        size="2",
        style=theme.ICON_BTN_STYLE,
    )


def tab_link(label: str, href: str, icon: str) -> rx.Component:
    # one tab in the bottom bar, current page is full color
    is_active = PlannerState.router.page.path == href
    return rx.link(
        rx.icon(icon, size=22),
        rx.text(label),
        href=href,
        class_name=rx.cond(is_active, "bottom-tab active", "bottom-tab"),
        underline="none",
    )


def bottom_tabs() -> rx.Component:
    # phones and small tablets get page tabs at the bottom instead of nav links up top.
    # shown under 768px, see style.css
    return rx.box(
        tab_link("Home", "/", "house"),
        tab_link("Plan", "/plan", "route"),
        tab_link("Explore", "/explore", "telescope"),
        tab_link("Help", "/help", "info"),
        class_name="bottom-tabs",
    )


def desktop_nav() -> rx.Component:
    return rx.hstack(
        brand("4"),
        rx.spacer(),
        rx.hstack(
            nav_link("Plan", "/plan"),
            nav_link("Explore", "/explore"),
            nav_link("Help", "/help"),
            #nav_link("Settings", "/settings"), temporarily removed
            spacing="4",
            margin_right="16px",
        ),
        rx.hstack(
            theme_toggle(),
            #put sign in button herer one day
            spacing="3",
            align_items="center",
        ),
        align_items="center",
        width="100%",
    )


def mobile_nav() -> rx.Component:
    return rx.hstack(
        brand("4"),
        rx.spacer(),
        theme_toggle(),
        spacing="3",
        align_items="center",
        width="100%",
    )


def navigation_layout(content: rx.Component, full_width: bool = False, zero_gap: bool = False, show_border: bool = True) -> rx.Component:
    return rx.vstack(
        # Navigation Bar
        rx.box(
            # only one of these is visible at a time, depending on screen width
            # full nav at 768px and up, logo + bottom tabs below. reflex's sm = 48em = 768px.
            # keep in sync with the 47.99em media query in style.css
            rx.box(desktop_nav(), width="100%", display=rx.breakpoints(initial="none", sm="block")),
            rx.box(mobile_nav(), width="100%", display=rx.breakpoints(initial="block", sm="none")),
            class_name="top-nav",   # sidebar color extends up behind the logo, see style.css
            position="sticky",
            top="0",
            z_index="100",
            background_color=theme.illini_blue,
            border_bottom=f"0.5px solid {theme.border}" if show_border else "none",
            # fixed height so everything that sits below the nav lines up exactly
            height=theme.NAV_HEIGHT,
            box_sizing="border-box",
            display="flex",
            align_items="center",
            padding_x="16px",
            width="100%",
        ),
        # Page Content Container
        rx.box(
            content,
            padding_x="0px" if full_width else "32px",
            padding_y="0px" if full_width else "25px",
            width="100%",
            max_width="none" if full_width else "1400px",
            margin="0" if full_width else "0 auto",
        ),
        bottom_tabs(),
        width="100%",
        min_height="100vh",
        background_color=theme.illini_blue,
        spacing="0",
    )