# register.py
import pygame
import sys
from user_manager import UserManager

pygame.init()
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Register - Virtual Physio")

TITLE_FONT = pygame.font.Font(None, 60)
FONT = pygame.font.Font(None, 36)
SMALL = pygame.font.Font(None, 28)
WHITE = (255,255,255)
BLACK = (0,0,0)

class RegisterScreen:
    def __init__(self):
        self.um = UserManager()
        self.username = ""
        self.password = ""
        self.name = ""
        self.age = ""
        self.active = "username"
        self.msg = ""

    def draw(self):
        screen.fill(WHITE)
        screen.blit(TITLE_FONT.render("Create New Account", True, BLACK), (230, 40))

        labels = ["Username:", "Password:", "Full Name:", "Age:"]
        fields = [self.username, "*" * len(self.password), self.name, self.age]

        for i, label in enumerate(labels):
            screen.blit(FONT.render(label, True, BLACK), (140, 160 + i*80))

            pygame.draw.rect(screen, BLACK, (330, 160 + i*80, 400, 40), 2)
            screen.blit(SMALL.render(str(fields[i]), True, BLACK), (340, 170 + i*80))

        screen.blit(SMALL.render("TAB to switch | ENTER to submit | ESC to return", True, BLACK), (140, 500))
        screen.blit(SMALL.render(self.msg, True, (200,0,0)), (140, 530))
        pygame.display.flip()

    def run(self):
        fields = ["username", "password", "name", "age"]
        current_index = 0

        clock = pygame.time.Clock()
        while True:
            self.draw()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return None

                    if event.key == pygame.K_TAB:
                        current_index = (current_index + 1) % len(fields)
                        self.active = fields[current_index]

                    elif event.key == pygame.K_RETURN:
                        if not all([self.username, self.password, self.name, self.age]):
                            self.msg = "Fill all fields!"
                        else:
                            try:
                                self.um.add_user(self.username, self.password, self.name, int(self.age))
                                self.msg = "Account created! Return to login."
                                return self.username
                            except ValueError:
                                self.msg = "User already exists."

                    elif event.key == pygame.K_BACKSPACE:
                        if self.active == "username":
                            self.username = self.username[:-1]
                        elif self.active == "password":
                            self.password = self.password[:-1]
                        elif self.active == "name":
                            self.name = self.name[:-1]
                        elif self.active == "age":
                            self.age = self.age[:-1]

                    else:
                        ch = event.unicode
                        if self.active == "username":
                            self.username += ch
                        elif self.active == "password":
                            self.password += ch
                        elif self.active == "name":
                            self.name += ch
                        elif self.active == "age" and ch.isdigit():
                            self.age += ch

            clock.tick(30)
