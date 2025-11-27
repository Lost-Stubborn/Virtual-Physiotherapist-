# exercises/bicep_curls.py
import cv2
import math
from base_exercise import BaseExercise

class BicepCurls(BaseExercise):
    requires_pose = True
    display_name = "Bicep Curls"

    def __init__(self):
        super().__init__()
        self.state = "down"
        self.feedback = ""

    def _angle(self, a, b, c):
        ax, ay = a
        bx, by = b
        cx, cy = c
        v1 = (ax-bx, ay-by)
        v2 = (cx-bx, cy-by)
        dot = v1[0]*v2[0] + v1[1]*v2[1]
        denom = (math.hypot(*v1)*math.hypot(*v2)) + 1e-6
        return math.degrees(math.acos(max(min(dot/denom,1),-1)))

    def detect(self, lm, frame):
        try:
            shoulder = (lm[12].x, lm[12].y)
            elbow = (lm[14].x, lm[14].y)
            wrist = (lm[16].x, lm[16].y)
        except:
            return frame, {"reps": self.reps, "feedback": "Show full arm", "last_state": self.state}

        angle = self._angle(shoulder, elbow, wrist)

        # thresholds
        UP = 55     # flexed
        DOWN = 145  # extended

        prev = self.state
        if angle < UP:
            self.state = "up"
        elif angle > DOWN:
            self.state = "down"
        else:
            self.state = "mid"

        if prev == "up" and self.state == "down":
            self.reps += 1
            self.feedback = "Good curl!"

        info = {
            "reps": self.reps,
            "feedback": f"{self.state} - Elbow angle {int(angle)}°",
            "last_state": self.state
        }
        return frame, info
