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
        # esc on a course page clicks its back button, on the plan page it closes the
        # add course panel. lives here so it's added once, not on every page load
        rx.el.script(
            "document.addEventListener('keydown', (e) => {"
            " if (e.key !== 'Escape') return;"
            " if (location.pathname.startsWith('/course/')) document.getElementById('course-back')?.click();"
            " else if (document.querySelector('.library-panel.open')) document.getElementById('library-close')?.click(); });"
        ),
        # tags the plan grid with "overflowing" while it's too wide and scrolls sideways,
        # so css can tell (style.css uses it to stretch the grid up to the add course panel).
        # rechecks on resize, after sidebar animations, and whenever the page changes.
        # once on, it only turns off when the grid fits with 40px to spare. stretching
        # the grid can make it fit, and without the buffer it would flip on/off forever
        rx.el.script(
            "(() => {"
            " const check = () => document.querySelectorAll('.plan-grid-scroll').forEach((g) => {"
            "  const on = g.classList.contains('overflowing');"
            "  const over = on ? g.scrollWidth > g.clientWidth - 40 : g.scrollWidth > g.clientWidth + 1;"
            "  if (on !== over) g.classList.toggle('overflowing', over);"
            # back from a course opened in the add course panel: put the sideways scroll
            # back where it was. runs as soon as the grid exists, before it's drawn
            "  if (window.__planScroll != null && document.querySelector('.library-panel.open')) {"
            "   g.scrollLeft = window.__planScroll;"
            "   window.__planScroll = null;"
            "  }"
            " });"
            " addEventListener('resize', check);"
            " document.addEventListener('transitionend', check);"
            " new MutationObserver(check).observe(document.documentElement,"
            "  {subtree: true, childList: true, attributes: true, attributeFilter: ['class']});"
            "})();"
        ),
        # swipe the add course bottom sheet down to close it on phones
        rx.el.script(src="/sheet.js", defer=True),
        # pdf/png plan downloads
        rx.el.script(src="/export.js", defer=True),
        rx.el.script(
            src="https://umami-production-07b7.up.railway.app/script.js",
            defer=True,
            custom_attrs={"data-website-id": "779aee42-e79c-4289-b881-65d70df59e21"},
        ),
    ],
)