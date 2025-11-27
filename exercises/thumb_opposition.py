# exercises/thumb_opposition.py
import cv2
import math
import time
from base_exercise import BaseExercise

class ThumbOpposition(BaseExercise):

    cue_steps = [
        "Raise your hand toward the camera with palm facing you",
        "Relax your fingers and make sure the thumb is visible",
        "Start by touching your thumb to your index fingertip",
        "Then touch your thumb to your middle fingertip",
        "Next, touch the thumb to your ring fingertip",
        "Finally, touch your thumb to your little fingertip"
    ]

    requires_hands = True
    display_name = "Thumb Opposition"

    def __init__(self):
        super().__init__()
        self.stage = 0
        self.sequence = [8, 12, 16, 20]  # index, middle, ring, pinky tips
        self.thumb_tip = 4
        self.last_touch_time = time.time()
        self.feedback = ""

    def _dist(self, a, b):
        return math.hypot(a[0]-b[0], a[1]-b[1])

    def detect(self, hand_landmarks, frame):
        lm = hand_landmarks.landmark
        thumb = (lm[self.thumb_tip].x, lm[self.thumb_tip].y)

        # normalized threshold relative to typical distances: 0.05 is conservative
        threshold = 0.05
        touched = None
        for idx, tip_idx in enumerate(self.sequence):
            fingertip = (lm[tip_idx].x, lm[tip_idx].y)
            if self._dist(thumb, fingertip) < threshold:
                touched = idx
                break

        now = time.time()
        if touched is not None:
            if touched == self.stage:
                self.stage += 1
                self.last_touch_time = now
                self.feedback = f"Touched {['Index','Middle','Ring','Pinky'][touched]}"
                if self.stage >= len(self.sequence):
                    self.reps += 1
                    self.stage = 0
                    self.feedback = "Completed one opposition cycle"
            else:
                self.feedback = f"Try {['Index','Middle','Ring','Pinky'][self.stage]} next"
        else:
            if now - self.last_touch_time > 2.5 and self.stage != 0:
                self.feedback = "Take your time - continue sequence"
            elif self.stage == 0:
                self.feedback = "Touch fingertip with thumb (Index→Pinky)"

        cv2.putText(frame, f"Stage: {self.stage}/{len(self.sequence)}", (10, 150),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,0,0), 2)

        info = {"reps": self.reps, "feedback": self.feedback, "last_state": f"Stage {self.stage}"}
        return frame, info
