import reflex as rx

from bthsplanner.theme import illini_blue, gradient, text, border, NAV_HEIGHT
from bthsplanner.backend import PlannerState, HomeState
from bthsplanner.components import (
    navigation_layout,
    course_detail_panel,
)
from data.courses import COURSE_CATALOG, MAJORS

# phone home counters, pulled from the data so they stay right
COURSE_COUNT = len(COURSE_CATALOG)
MAJOR_COUNT = len(MAJORS)


def stat(number: str, label: str) -> rx.Component:
    return rx.vstack(
        rx.text(number, class_name="home-stat-num"),
        rx.text(label, class_name="home-stat-label"),
        spacing="0",
        align_items="start",
    )


def mobile_hero() -> rx.Component:
    # phones only (see style.css): full screen, phrase + button up top, building along the bottom
    return rx.box(
        rx.vstack(
            rx.text(HomeState.hero_phrase, class_name="home-phrase"),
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
        rx.image(src="building.png", class_name="home-building"),
        rx.icon("chevron-down", size=22, class_name="home-scroll-hint"),
        class_name="home-mobile-hero",
    )


def mobile_extras() -> rx.Component:
    # phones only: counters + random courses, sits between the hero and about
    return rx.vstack(
        rx.hstack(
            stat(str(COURSE_COUNT), "courses"),
            stat(str(MAJOR_COUNT), "majors"),
            rx.cond(
                HomeState.student_count != "",
                stat(HomeState.student_count, "plans"),
            ),
            width="100%",
            justify="between",
        ),
        rx.vstack(
            rx.hstack(
                rx.text("Discover a course", class_name="home-section-label"),
                rx.spacer(),
                rx.icon_button(
                    rx.icon("refresh-cw", size=14),
                    on_click=HomeState.shuffle_courses,
                    variant="ghost",
                    color_scheme="gray",
                    size="1",
                    aria_label="Shuffle courses",
                    style={"color": text, "margin": "0", "cursor": "pointer"},
                ),
                width="100%",
                align_items="center",
            ),
            # tapping one opens the same details panel explore uses
            rx.flex(
                rx.foreach(
                    HomeState.discover_courses,
                    lambda c: rx.el.button(c, on_click=PlannerState.open_course_panel(c), class_name="chip"),
                ),
                wrap="wrap",
                gap="8px",
                width="100%",
            ),
            spacing="2",
            width="100%",
        ),
        rx.link(
            rx.el.button(
                rx.icon("telescope", size=16),
                rx.text.span("Explore courses"),
                class_name="toolbar-btn home-explore-btn",
            ),
            href="/explore",
            underline="none",
            width="100%",
        ),
        spacing="6",
        width="100%",
        class_name="home-mobile-extras",
    )



@rx.page(route="/", title="BTHS Planner", description="Brooklyn Tech's Course Planner", on_load=[PlannerState.change_tab("Home"), PlannerState.close_course_details, HomeState.on_load])
def home_page() -> rx.Component:
    home_page_content = rx.box(
        mobile_hero(),
        # --- HERO SECTION (desktop) ---
        rx.box(
            # text takes whatever width the image leaves, so it wraps instead of overlapping
            rx.vstack(
                rx.heading(
                    "Planning at scale for the nation's largest high school",
                    font_size="45px",
                    color="white",
                    weight="bold",
                    line_height="1.1",
                    text_wrap="balance",
                ),
                align_items="start",
                flex="1",
                min_width="0",
                padding_left="3rem",
                padding_bottom="3rem",
            ),
            rx.image(
                src="building.png",
                height="120%",          # same size the old scale(1.2) gave
                width="auto",
                max_width="55%",        # image never takes more than 55% so the text always has room
                flex_shrink="0",
                object_fit="contain",
                object_position="bottom right",
            ),
            display="flex",
            align_items="flex-end",     # both sit at the bottom
            justify_content="space-between",
            background=rx.color_mode_cond(
                f"linear-gradient(180deg in oklch, {illini_blue} 0%, {gradient} 70%, {gradient} 100%)",
                f"linear-gradient(180deg in oklch, {illini_blue} 0%, {gradient} 70%, {gradient} 100%)",
            ),
            width="100vw",
            height=f"calc(100vh - {NAV_HEIGHT})",
            position="relative",
            overflow="hidden",
            class_name="home-desktop-hero",   # hidden on phones, see style.css
        ),
        mobile_extras(),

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
                        href="https://docs.google.com/forms/d/e/1FAIpQLSebmbV4Ce9doWAPPl86DheyuMYkaYKGf_dxDp0k2z1sfz0BSQ/viewform?usp=header",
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
        course_detail_panel(),   # opened by the discover pills on phones
        width="100%",
        overflow_x="hidden",
    )
    return navigation_layout(home_page_content, full_width = True, show_border = False)