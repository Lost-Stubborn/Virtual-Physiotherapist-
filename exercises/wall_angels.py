# exercises/wall_angels.py
import cv2
import math
from base_exercise import BaseExercise

class WallAngels(BaseExercise):
    requires_pose = True
    display_name = "Wall Angels"

    def __init__(self):
        super().__init__()
        self.state = "down"
        self.feedback = ""

    def detect(self, lm, frame):
        try:
            # Right arm landmarks
            r_sh = lm[12]; r_el = lm[14]; r_wr = lm[16]
            # Left arm landmarks
            l_sh = lm[11]; l_el = lm[13]; l_wr = lm[15]
        except:
            return frame, {"reps": self.reps, "feedback": "Stand fully in view", "last_state": self.state}

        # WRIST height -> key for up-down
        right_up = r_wr.y < r_sh.y - 0.05
        left_up  = l_wr.y < l_sh.y - 0.05

        right_down = r_wr.y > r_sh.y + 0.05
        left_down  = l_wr.y > l_sh.y + 0.05

        both_up = right_up and left_up
        both_down = right_down and left_down

        prev = self.state

        if both_up:
            self.state = "up"
            self.feedback = "Arms up — keep elbows wide"
        elif both_down:
            self.state = "down"
            self.feedback = "Arms down — stay upright"
        else:
            self.state = "moving"
            self.feedback = "Sliding… keep arms touching the wall"

        # Rep = up → down
        if prev == "up" and self.state == "down":
            self.reps += 1
            self.feedback = "Good wall angel!"

        info = {
            "reps": self.reps,
            "feedback": self.feedback,
            "last_state": self.state
        }
        return frame, info
