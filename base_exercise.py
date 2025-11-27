# base_exercise.py
class BaseExercise:
    """
    Interface for exercises. Subclass this for every exercise.
    - requires_hands: True if uses Mediapipe Hands landmarks
    - requires_pose: True if uses Mediapipe Pose landmarks
    """

    requires_hands = False
    requires_pose = False
    display_name = "Base Exercise"

    def __init__(self):
        self.reps = 0
        self.feedback = ""
        self.state = "idle"

    def detect(self, landmarks, frame):
        """
        Run detection logic and draw on frame.
        landmarks:
            - if requires_hands: `hand_landmarks` object (with .landmark list)
            - if requires_pose: list-like pose landmarks (landmark objects with .x/.y/.z)
        frame: BGR image
        Returns: frame, info_dict
        info_dict keys: "reps" (int), "feedback" (str), "last_state" (str)
        """
        raise NotImplementedError
