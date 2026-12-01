import math

import reflex as rx

from bthsplanner.theme import gradient, text, border
from bthsplanner.backend import PlannerState, HomeState
from bthsplanner.backend.constants import FEEDBACK_FORM_URL
from bthsplanner.components import (
    navigation_layout,
)
from data.courses import COURSE_CATALOG, MAJORS


# hero bullet counts, pulled from the data so they stay right
COURSE_COUNT = len(COURSE_CATALOG)
MAJOR_COUNT = len(MAJORS)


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
            rx.text(HomeState.hero_phrase, class_name="home-phrase"),
            # same icons as the plan / explore tabs in the bottom bar
            rx.el.ul(
                rx.el.li(rx.icon("route", size=18), "Plan every year with scheduling constraints"),
                rx.el.li(rx.icon("telescope", size=18), f"Explore {COURSE_COUNT} courses and {MAJOR_COUNT} majors"),
                class_name="home-bullets",
            ),
            rx.link(
                rx.el.button(
                    rx.text.span("Go to plan"),
                    rx.icon("arrow-right", size=18),
                    class_name="home-go-btn",
                ),
                href="/plan",
                underline="none",
            ),
            spacing="4",
            align_items="start",
            class_name="home-hero-text",
        ),
        # abstract plan cards, one image per theme. style.css shows the right one
        rx.box(
            rx.image(src="/plan_cards_dark.svg", alt="", class_name="plan-cards-dark"),
            rx.image(src="/plan_cards_light.svg", alt="", class_name="plan-cards-light"),
            class_name="home-drawing",
        ),
        rx.text("scroll, there's more", class_name="home-scroll-note"),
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