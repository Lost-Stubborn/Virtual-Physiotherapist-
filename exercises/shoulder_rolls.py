# exercises/shoulder_rolls.py
import cv2
from base_exercise import BaseExercise

class ShoulderRolls(BaseExercise):
    requires_pose = True
    display_name = "Shoulder Rolls"

    def __init__(self):
        super().__init__()
        self.state = "neutral"
        self.direction = "forward"  # forward first, then backward
        self.feedback = ""

    def detect(self, lm, frame):
        try:
            r_sh = lm[12]  # right shoulder
        except:
            return frame, {"reps": self.reps, "feedback": "Show upper body", "last_state": self.state}

        # Track shoulder vertical movement
        y = r_sh.y

        # Simple cyclic detection
        top = y < 0.40
        bottom = y > 0.55

        prev = self.state

        if top:
            self.state = "top"
        elif bottom:
            self.state = "bottom"
        else:
            self.state = "mid"

        # count cycle (top -> bottom)
        if prev == "top" and self.state == "bottom":
            self.reps += 1
            self.feedback = f"Good {self.direction} roll!"
            # swap direction after 10 reps if needed
            if self.reps % 10 == 0:
                self.direction = "backward" if self.direction == "forward" else "forward"

        info = {
            "reps": self.reps,
            "feedback": f"{self.direction} roll — {self.feedback}",
            "last_state": self.state
        }
        return frame, info
