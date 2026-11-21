import reflex as rx

# importing the pages package is what registers every @rx.page route
from bthsplanner.pages import hide_watermark_style

app = rx.App(
    stylesheets=["/style.css"],
    style=hide_watermark_style,
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.meta(property="og:image", content="https://bthsplanner.com/preview.png"),
        rx.el.meta(name="twitter:card", content="summary_large_image"),
        rx.el.meta(name="twitter:image", content="https://bthsplanner.com/preview.png"),
        rx.el.link(rel="icon", type="image/png", href="/favicon.ico"),
        # makes sure ios treats the home screen version as an app, not a browser tab
        rx.el.meta(name="apple-mobile-web-app-capable", content="yes"),
        # tags <html> as "standalone" when opened from the home screen, before the
        # page draws. style.css uses it for the bottom tab spacing
        rx.el.script(
            "if (navigator.standalone || matchMedia('(display-mode: standalone)').matches)"
            " document.documentElement.classList.add('standalone');"
        ),
        # esc on a course page clicks its back button. lives here so it's added once,
        # not again every time a course page opens
        rx.el.script(
            "document.addEventListener('keydown', (e) => {"
            " if (e.key === 'Escape' && location.pathname.startsWith('/course/'))"
            " document.getElementById('course-back')?.click(); });"
        ),
        rx.el.script(
            src="https://umami-production-07b7.up.railway.app/script.js",
            defer=True,
            custom_attrs={"data-website-id": "779aee42-e79c-4289-b881-65d70df59e21"},
        ),
    ],
)