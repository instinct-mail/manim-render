from manim import *


class TestScene(Scene):
    """Smoke test: shapes + English text. Runs anywhere Manim runs."""

    def construct(self):
        sq = Square(side_length=2.5, color=BLUE, stroke_width=6)
        ci = Circle(radius=1.4, color=YELLOW, stroke_width=6)

        self.play(Create(sq), run_time=1)
        self.play(Transform(sq, ci), run_time=1.5)
        self.play(FadeOut(sq), run_time=0.5)

        t = Text("Manim on GitHub Actions", font_size=46)
        s = Text("free Ubuntu runner / 720p30", font_size=26, color=GREY_B)
        s.next_to(t, DOWN, buff=0.3)
        g = VGroup(t, s).move_to(ORIGIN)

        self.play(Write(t), run_time=1.5)
        self.play(FadeIn(s, shift=UP * 0.2), run_time=0.8)
        self.play(g.animate.scale(0.9), run_time=0.6)
        self.wait(0.5)


class ArabicScene(Scene):
    """Arabic shaping / RTL check with Noto Sans Arabic."""

    def construct(self):
        title = Text("مانيم على جيتهاب", font="Noto Sans Arabic", font_size=54)
        line = Text(
            "رندر مجاني على GitHub Actions",
            font="Noto Sans Arabic",
            font_size=30,
            color=YELLOW,
        )
        line.next_to(title, DOWN, buff=0.4)

        self.play(FadeIn(title, shift=UP * 0.3), run_time=1)
        self.play(FadeIn(line), run_time=1)
        self.wait(1)
