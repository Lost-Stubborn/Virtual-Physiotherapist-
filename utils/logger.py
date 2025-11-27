import os
import csv
from datetime import datetime

class Logger:
    def __init__(self, username):
        self.username = username

        # Create user folder
        self.base_dir = os.path.join("records", username)
        os.makedirs(self.base_dir, exist_ok=True)

        # Log file path
        self.log_file = os.path.join(self.base_dir, "logs.csv")

        # Create CSV if missing
        if not os.path.exists(self.log_file):
            with open(self.log_file, "w", newline="") as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow(["Timestamp", "Exercise", "Reps", "Feedback"])

    def log(self, exercise_name, reps, feedback):
        with open(self.log_file, "a", newline="") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                exercise_name,
                reps,
                feedback
            ])






# # utils/logger.py
# import csv
# import os
# from datetime import datetime

# LOG_DIR = "user_data/logs"

# class Logger:
#     def __init__(self, username):
#         self.username = username
#         os.makedirs(LOG_DIR, exist_ok=True)
#         self.file = os.path.join(LOG_DIR, f"{username}_log.csv")
#         if not os.path.exists(self.file):
#             with open(self.file, "w", newline="") as f:
#                 writer = csv.writer(f)
#                 writer.writerow(["timestamp", "exercise", "reps", "feedback"])

#     def log(self, exercise, reps, feedback):
#         with open(self.file, "a", newline="") as f:
#             writer = csv.writer(f)
#             writer.writerow([datetime.now().isoformat(), exercise, reps, feedback])
