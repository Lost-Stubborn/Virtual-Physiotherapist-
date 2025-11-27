# exercises/standing_chest_opener.py
import cv2
from base_exercise import BaseExercise

class StandingChestOpener(BaseExercise):
    requires_pose = True
    display_name = "Standing Chest Opener Stretch"

    def __init__(self):
        super().__init__()
        self.base_width = None
        self.state = "relaxed"
        self.feedback = ""

    def _dist(self, a, b):
        return ((a.x - b.x)**2 + (a.y - b.y)**2)**0.5

    def detect(self, lm, frame):
        try:
            left_sh = lm[11]
            right_sh = lm[12]
            left_w  = lm[15]
            right_w = lm[16]
        except:
            return frame, {"reps": self.reps, "feedback":"Stand straight facing camera",
                           "last_state":self.state}

        width = self._dist(left_sh, right_sh)

        if self.base_width is None:
            self.base_width = width

        # Determine if chest is open (arms stretched outward)
        arms_open = left_w.x < left_sh.x - 0.10 and right_w.x > right_sh.x + 0.10

        # Shoulders squeezed → width decreases
        squeezed = width < self.base_width * 0.93

        prev = self.state

        if arms_open and squeezed:
            self.state = "open"
            self.feedback = "Chest open — hold"
        else:
            self.state = "relaxed"
            self.feedback = "Relax"

        if prev == "open" and self.state == "relaxed":
            self.reps += 1
            self.feedback = "Good chest opener!"

        info = {
            "reps": self.reps,
            "feedback": self.feedback,
            "last_state": self.state
        }
        return frame, info
