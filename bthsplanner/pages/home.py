import math

import reflex as rx

from bthsplanner.theme import gradient, text, border
from bthsplanner.backend import PlannerState, HomeState
from bthsplanner.backend.constants import FEEDBACK_FORM_URL
from bthsplanner.components import (
    navigation_layout,
    icon,
)
from data.courses import COURSE_CATALOG, MAJORS


# hero bullet counts, pulled from the data so they stay right
COURSE_COUNT = len(COURSE_CATALOG)
MAJOR_COUNT = len(MAJORS)


# filled, two-tone versions of the bullet icons in real-world colors.
# shapes are lucide's (same as rx.icon), just with fills added, so they still
# match the outline icons used everywhere else
_ICON_OPEN = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" '
    'fill="none" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">'
)

BULLET_ICONS = {
    # brass tube, dark lens + mount, wooden legs
    "telescope": _ICON_OPEN + """
        <path stroke="#6b4a1a" d="m16 21-3.105-6.21"/>
        <path stroke="#6b4a1a" d="m8 21 3.105-6.21"/>
        <path fill="#e0a93b" stroke="#8a5a12" d="m10.065 12.493-6.18 1.318a.934.934 0 0 1-1.108-.702l-.537-2.15a1.07 1.07 0 0 1 .691-1.265l13.504-4.44L17.892 10.823L13.56 11.747z"/>
        <path fill="#8a5a12" stroke="#8a5a12" d="M16.485 5.94a2 2 0 0 1 1.455-2.425l1.09-.272a1 1 0 0 1 1.212.727l1.515 6.06a1 1 0 0 1-.727 1.213l-1.09.272a2 2 0 0 1-2.425-1.455z"/>
        <path stroke="#fbe3a8" stroke-width="1.25" d="m6.158 8.633 1.114 4.456"/>
        <circle fill="#8a5a12" stroke="#8a5a12" cx="12" cy="13" r="2"/>
    </svg>""",
    # folded paper map: green panels, middle one lighter
    "map": _ICON_OPEN + """
        <path fill="#7fcc95" d="M14.106 5.553a2 2 0 0 0 1.788 0l3.659-1.83A1 1 0 0 1 21 4.619v12.764a1 1 0 0 1-.553.894l-4.553 2.277a2 2 0 0 1-1.788 0l-4.212-2.106a2 2 0 0 0-1.788 0l-3.659 1.83A1 1 0 0 1 3 19.381V6.618a1 1 0 0 1 .553-.894l4.553-2.277a2 2 0 0 1 1.788 0z"/>
        <path fill="#c3ebcd" d="M9 3.236 15 5.764v15L9 18.236z"/>
        <path stroke="#25784a" d="M14.106 5.553a2 2 0 0 0 1.788 0l3.659-1.83A1 1 0 0 1 21 4.619v12.764a1 1 0 0 1-.553.894l-4.553 2.277a2 2 0 0 1-1.788 0l-4.212-2.106a2 2 0 0 0-1.788 0l-3.659 1.83A1 1 0 0 1 3 19.381V6.618a1 1 0 0 1 .553-.894l4.553-2.277a2 2 0 0 1 1.788 0z"/>
        <path stroke="#25784a" d="M15 5.764v15"/>
        <path stroke="#25784a" d="M9 3.236v15"/>
    </svg>""",
    # red pdf with a lighter folded corner and a white download arrow
    "file-down": _ICON_OPEN + """
        <path fill="#e5484d" stroke="#b4282e" d="M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"/>
        <path fill="#f6a5a7" stroke="#b4282e" d="M14 2v5a1 1 0 0 0 1 1h5z"/>
        <path stroke="#fff" stroke-width="2" d="M12 18v-6"/>
        <path stroke="#fff" stroke-width="2" d="m9 15 3 3 3-3"/>
    </svg>""",
}


def bullet_icon(name: str) -> rx.Component:
    return rx.html(BULLET_ICONS[name], line_height="0", display="inline-flex")


def _wave_grid_svg() -> str:
    # wavy blueprint grid that runs across the bottom of the hero and a bit into
    # the section below. built once at import. viewBox gets stretched to the page
    # width, non-scaling-stroke keeps lines 1.5px. the hero ends ~62% of the way down
    w, h = 1200, 360
    paths = []

    # horizontal lines: sine waves, 1.5 waves across. each row shifts phase a bit
    # so they drift apart as they go down
    for base, amp, phase in [(95, 20, 0.0), (150, 23, 0.6), (210, 24, 1.3), (268, 20, 2.1)]:
        pts = []
        for x in range(0, w + 1, 10):
            y = base + amp * math.sin(x / w * 3 * math.pi + phase)
            pts.append(f"{x},{y:.1f}")
        paths.append("M" + " L".join(pts))

    # vertical lines: uneven start and end heights (different pattern top vs bottom,
    # not a mirror), slight s-curve lean
    n = 22
    for i in range(n + 1):
        x = i * w / n
        top = 15 + 50 * (0.5 + 0.5 * math.sin(i * 1.7))
        bottom = 300 + 50 * (0.5 + 0.5 * math.sin(i * 2.3 + 1))
        lean = 26 * math.sin(i * 0.45)
        c1y = top + (bottom - top) / 3
        c2y = top + 2 * (bottom - top) / 3
        paths.append(
            f"M{x:.1f},{top:.1f} C{x + lean * 0.4:.1f},{c1y:.1f} "
            f"{x + lean * 0.9:.1f},{c2y:.1f} {x + lean * 0.5:.1f},{bottom:.1f}"
        )

    d = " ".join(paths)
    return (
        f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true">'
        f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="2" '
        f'vector-effect="non-scaling-stroke"/></svg>'
    )


WAVE_GRID_SVG = _wave_grid_svg()


def mobile_hero() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.text("The easiest way to plan four years at Tech", class_name="home-phrase"),
            rx.el.ul(
                # numbers in accent blue, icons are the filled ones from BULLET_ICONS
                rx.el.li(
                    bullet_icon("telescope"),
                    rx.text.span(
                        "Explore ",
                        rx.text.span(str(COURSE_COUNT), class_name="home-num"),
                        " courses and ",
                        rx.text.span(str(MAJOR_COUNT), class_name="home-num"),
                        " majors",
                    ),
                    class_name="ic-telescope",
                ),
                rx.el.li(bullet_icon("map"), "Check your plan against AP and period limits automatically", class_name="ic-map"),
                rx.el.li(bullet_icon("file-down"), "Export your plan to show your guidance counselor", class_name="ic-file"),
                class_name="home-bullets",
            ),
            # main action filled, explore is the quieter second button
            rx.hstack(
                rx.link(
                    rx.el.button(
                        rx.text.span("Go to plan"),
                        rx.icon("arrow-right", size=16),
                        class_name="home-btn primary",
                    ),
                    href="/plan",
                    underline="none",
                ),
                rx.link(
                    rx.el.button(
                        rx.text.span("Explore courses"),
                        class_name="home-btn secondary",
                    ),
                    href="/explore",
                    underline="none",
                ),
                spacing="3",
                wrap="wrap",
            ),
            spacing="4",
            align_items="start",
            class_name="home-hero-text",
        ),
        # abstract plan cards, one image per theme. style.css shows the right one
        rx.box(
            rx.image(src="/plan_cards_dark.svg?v=4", alt="", class_name="plan-cards-dark"),
            rx.image(src="/plan_cards_light.svg?v=2", alt="", class_name="plan-cards-light"),
            class_name="home-drawing",
        ),
        class_name="home-mobile-hero",
    )


@rx.page(route="/", title="BTHS Planner", description="Brooklyn Tech's Course Planner", on_load=[PlannerState.change_tab("Home"), PlannerState.reset_course_nav, HomeState.on_load])
def home_page() -> rx.Component:
    home_page_content = rx.box(
        # wrapper so the wave grid can hang past the bottom of the hero.
        # grid goes first so the hero draws on top
        rx.box(
            rx.html(WAVE_GRID_SVG, class_name="home-wave-grid"),
            mobile_hero(),
            class_name="home-top",
        ),

        # --- ABOUT SECTION ---
        rx.box(
            rx.container(
                rx.vstack(
                    rx.heading("About", font_size = "40px", margin_bottom="1rem", class_name="home-about-title"),
                    rx.text(
                        "BTHS Planner is built specifically for Brooklyn Technical High School students to map out their high school career. Whether you are navigating your major courses, electives, AP requirements, this platform makes planning seamless and intuitive."
                        ,
                        font_size = "20px",
                        line_height="1.7",
                        margin_bottom="1rem",
                        text_align="center",
                        font_weight="500",
                        class_name="home-about-text",
                    ),
                    rx.text(
                        "BTHS Planner is currently in Beta, which means it is still developing, may contain bugs, and is provided as is. We are always open to feedback and suggestions to improve the platform.", 
                        font_size = "20px",         
                        line_height="1.7",
                        margin_bottom="1rem",
                        font_weight="500",
                        text_align="center",
                        class_name="home-about-text"),
                    rx.divider(border_color= border),
                    rx.spacer(),
                    rx.heading("Contact", font_size = "15px", margin_bottom = "5px",),
                    rx.link(
                        rx.button(
                            "Feedback",
                            color=text,
                            border=f"2px solid {text}",
                            border_radius="9999px",
                            background="transparent",
                            height="36px",
                            padding_x="20px",
                            font_size="14px",
                            font_weight="medium",
                            transition="all 0.2s ease",
                            _hover={
                                "color": gradient,
                                "border_color": gradient,
                                "background": "transparent",
                            },
                        ),
                        href=FEEDBACK_FORM_URL,
                        is_external=True,
                        text_decoration="none",
                    ),
                    rx.link(
                        rx.hstack(
                            
                            rx.text(
                                "Everett Whidden", 
                                color="inherit", 
                                weight="medium", 
                                font_size="14px"
                            ),
                            # Standalone LinkedIn Logo (No background tile, color customizable via 'fill')
                            rx.html(
                                f"""
                                <svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="currentColor" style="display: block;">
                                    <path d="M19 3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14m-.5 15.5v-5.3a3.26 3.26 0 0 0-3.26-3.26c-.85 0-1.84.52-2.28 1.3v-1.11h-2.79v8.37h2.79v-4.93c0-.77.62-1.4 1.39-1.4a1.4 1.4 0 0 1 1.4 1.4v4.93h2.75M6.88 8.56a1.68 1.68 0 0 0 1.68-1.68c0-.93-.75-1.69-1.68-1.69a1.69 1.69 0 0 0-1.69 1.69c0 .93.76 1.68 1.69 1.68m1.39 9.94v-8.37H5.5v8.37h2.77z"/>
                                </svg>
                                """
                            ),
                            spacing="2",
                            align="center",
                        ),
                        href="https://www.linkedin.com/in/everettwhidden",
                        is_external=True,
                        color = text,
                        text_decoration="none",                   
                        transition="color 0.1s ease",
                        _hover={"color": gradient},
                    ),
                    spacing="5",
                    align="center",
                    align_items="center",
                    max_width="800px",
                    margin_x="auto"
                ),
                padding_y="6rem",
                class_name="home-about",
            ),
            width="100%",
        ),
        width="100%",
        overflow_x="hidden",
    )
    return navigation_layout(home_page_content, full_width = True)