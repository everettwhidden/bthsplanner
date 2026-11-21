import random

import reflex as rx

from data.courses import COURSE_CATALOG
from .constants import HERO_PHRASES, DISCOVER_COURSE_COUNT, DISCOVER_SKIP


class HomeState(rx.State):
    hero_phrase: str = HERO_PHRASES[0]
    discover_courses: list[str] = []

    def on_load(self):
        # new phrase + new courses every visit
        self.hero_phrase = random.choice(HERO_PHRASES)
        self.shuffle_courses()

    def shuffle_courses(self):
        pool = [c for c in COURSE_CATALOG if c not in DISCOVER_SKIP]
        self.discover_courses = random.sample(pool, DISCOVER_COURSE_COUNT)
