# menu_ui.py
import pygame

pygame.init()

WIDTH, HEIGHT = 900, 600
WHITE = (255,255,255)
BLACK = (0,0,0)
GRAY = (220,220,220)
LIGHT_GRAY = (245,245,245)
BLUE = (80,120,200)
DARK_BLUE = (60,90,160)

FONT = pygame.font.Font(None, 38)
SMALL = pygame.font.Font(None, 28)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Virtual Geriatric Physiotherapy Assistant")


class MenuUI:
    def __init__(self, exercise_list):
        self.exercises = exercise_list
        self.active_tab = "exercises"
        self.scroll_offset = 0
        self.max_scroll = max(0, (len(exercise_list) * 80) - 420)

    def draw_navbar(self):
        pygame.draw.rect(screen, DARK_BLUE, (0, 0, WIDTH, 60))

        # Buttons: Exercises | Dashboard | Logout | Exit
        options = ["Exercises", "Dashboard", "Logout", "Exit"]
        positions = [50, 250, 450, 650]

        for text, x in zip(options, positions):
            color = WHITE if text.lower() == self.active_tab else GRAY
            txt = FONT.render(text, True, color)
            screen.blit(txt, (x, 15))

        self.nav_buttons = {
            "exercises": pygame.Rect(50, 0, 150, 60),
            "dashboard": pygame.Rect(250, 0, 180, 60),
            "logout": pygame.Rect(450, 0, 150, 60),
            "exit": pygame.Rect(650, 0, 120, 60),
        }

    def draw_exercises(self):
        y = 80 - self.scroll_offset
        self.exercise_buttons = []

        for ex in self.exercises:
            rect = pygame.Rect(40, y, 820, 60)
            pygame.draw.rect(screen, WHITE, rect)
            pygame.draw.rect(screen, BLACK, rect, 2)

            text = FONT.render(ex, True, BLACK)
            screen.blit(text, (60, y + 15))

            self.exercise_buttons.append((rect, ex))
            y += 75  # spacing

    def handle_click(self, pos):
        # Navbar clicks
        for tab, rect in self.nav_buttons.items():
            if rect.collidepoint(pos):
                if tab == "exercises":
                    self.active_tab = "exercises"
                    return None
                if tab == "dashboard":
                    return "dashboard"
                if tab == "logout":
                    return "logout"
                if tab == "exit":
                    return "exit"

        # Exercise clicks
        if self.active_tab == "exercises":
            for rect, ex_name in self.exercise_buttons:
                if rect.collidepoint(pos):
                    return ("exercise", ex_name)

        return None

    def run(self):
        clock = pygame.time.Clock()

        while True:
            screen.fill(LIGHT_GRAY)
            self.draw_navbar()

            if self.active_tab == "exercises":
                self.draw_exercises()

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "exit", None

                if event.type == pygame.MOUSEBUTTONDOWN:
                    # Click
                    action = self.handle_click(event.pos)
                    if action:
                        return action

                if event.type == pygame.MOUSEWHEEL:
                    # Scroll wheel
                    self.scroll_offset -= event.y * 30
                    if self.scroll_offset < 0:
                        self.scroll_offset = 0
                    if self.scroll_offset > self.max_scroll:
                        self.scroll_offset = self.max_scroll

            clock.tick(60)
