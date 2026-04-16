from manim import *
import numpy as np


class BeatingHeart(Scene):
    def construct(self):
        # 1. Define the parametric equation for a heart shape
        def heart_shape(t):
            # Classic heart math equation
            x = 16 * np.sin(t) ** 3
            y = 13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)
            # Scale down to fit the screen coordinates well
            return np.array([x / 4, y / 4, 0])

        # 2. Create the "Glow" effect using multiple layered strokes
        heart_group = VGroup()

        # Outer glowing layers
        for i in range(5, 0, -1):
            layer = ParametricFunction(heart_shape, t_range=[0, 2 * PI], fill_opacity=0)
            # Increasing width and decreasing opacity for a neon/particle glow look
            layer.set_stroke(color=RED, width=2 + i * 5, opacity=0.15)
            heart_group.add(layer)

        # Core bright solid heart
        core_heart = ParametricFunction(heart_shape, t_range=[0, 2 * PI])
        core_heart.set_stroke(color=RED_A, width=3)  # Bright red/white core
        core_heart.set_fill(color=RED_E, opacity=0.6)
        heart_group.add(core_heart)

        # Center the heart on screen
        heart_group.move_to(ORIGIN)

        # Initial draw animation
        self.play(Create(heart_group), run_time=2, rate_func=smooth)

        # 3. Animate the heartbeat (10 second loop to reach ~12 seconds total)
        # We simulate a real "lub-dub" heartbeat rhythm
        for _ in range(10):
            # "Lub" (First quick expansion)
            self.play(
                heart_group.animate.scale(1.15),
                run_time=0.15,
                rate_func=there_and_back,
            )
            # "Dub" (Second slightly larger expansion)
            self.play(
                heart_group.animate.scale(1.25),
                run_time=0.25,
                rate_func=there_and_back,
            )
            # Resting pause between beats
            self.wait(0.6)
