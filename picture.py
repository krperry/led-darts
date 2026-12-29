"""Draws LED Darts: the white box of 1980 with one of its two cards, and a
full dartboard. The pictures on the cards are made for this game."""
import math

import pygame

from board import BULL, DOUBLE, NUMBERS, OUTER, TRIPLE, middle, short
from device import CYAN, Device
from game import CRICKET, REACH
from panel import BLACK, RED, WHITE, YELLOW

CREAM, NIGHT = (236, 226, 196), (26, 26, 28)
WARM, LEAF = (190, 50, 44), (28, 120, 66)
# where the six lights are, in a card of 100 by 100
PLACES = ((50, 50), (24, 22), (76, 22), (76, 60), (24, 60), (50, 88))
WILD = ((26, 14), (74, 14), (26, 44), (74, 44), (26, 76), (74, 76))


class Board(Device):
    CASE, TRIM = (74, 32, 30), (244, 214, 120)

    def ring(self, surface, center, inner, outer, colors) -> None:
        """Twenty parts of a ring, in two colours."""
        for i in range(20):
            points = []
            for far, steps in ((inner, range(5)), (outer, range(4, -1, -1))):
                for j in steps:
                    turn = math.radians(18 * i - 9 + j * 4.5)
                    points.append((center[0] + far * math.sin(turn),
                                   center[1] - far * math.cos(turn)))
            pygame.draw.polygon(surface, colors[i % 2], points)
            if self.contrast:
                pygame.draw.polygon(surface, WHITE, points, 1)

    def dartboard(self, surface, center, scale, numbers=True) -> None:
        def size(mm): return mm * scale
        plain = self.contrast
        pygame.draw.circle(surface, BLACK if plain else (14, 14, 16), center,
                           size(200))
        pygame.draw.circle(surface, (150, 150, 150), center, size(200), 2)
        fields = ((50, 50, 50), BLACK) if plain else (NIGHT, CREAM)
        rings = (BLACK, (90, 90, 90)) if plain else (WARM, LEAF)
        self.ring(surface, center, size(OUTER), size(DOUBLE[0]), fields)
        self.ring(surface, center, size(TRIPLE[0]), size(TRIPLE[1]), rings)
        self.ring(surface, center, size(DOUBLE[0]), size(DOUBLE[1]), rings)
        pygame.draw.circle(surface, rings[1], center, size(OUTER))
        pygame.draw.circle(surface, rings[0], center, max(3, size(6.35)))
        if numbers:
            for i, number in enumerate(NUMBERS):
                turn = math.radians(18 * i)
                self.text(surface, str(number), (
                    center[0] + size(186) * math.sin(turn),
                    center[1] - size(186) * math.cos(turn)),
                    int(size(20)))

    # ---- the original ----------------------------------------------------
    def handheld(self, surface, play) -> None:
        g = play.game
        self.body(surface, (400, 136, 400, 536), (232, 230, 222), radius=26)
        card = pygame.Rect(432, 160, 336, 320)
        darts = g.card == "darts"
        pygame.draw.rect(surface, BLACK if self.contrast else
                         (214, 150, 40) if darts else (30, 112, 58), card)
        if darts:
            self.dartboard(surface, card.center, 0.74, False)
        places = PLACES if darts else WILD
        for i, ((x, y), (name, points)) in enumerate(zip(places, g.lights)):
            spot = (card.x + x * card.w // 100, card.y + y * card.h // 100)
            on = i == g.light
            pygame.draw.circle(surface, BLACK, spot, 15)
            pygame.draw.circle(surface, WHITE, spot, 15, 1)
            self.lamp(surface, spot, on, RED, 12)
            label = f"{points}" if darts else f"{name.upper()} {points}"
            box = self.font(15).render(label, True, WHITE).get_rect(
                center=(spot[0], spot[1] + 26))
            pygame.draw.rect(surface, BLACK, box.inflate(8, 2))
            self.text(surface, label, box.center, 15)
        pygame.draw.rect(surface, BLACK if self.contrast else (190, 36, 40),
                         (432, 492, 336, 160), border_radius=10)
        if self.contrast:
            pygame.draw.rect(surface, WHITE, (432, 492, 336, 160), 2,
                             border_radius=10)
        self.text(surface, "RESET   ON", (510, 508), 14)
        pygame.draw.rect(surface, BLACK, (470, 520, 80, 30))
        pygame.draw.rect(surface, WHITE, (514, 523, 32, 24))
        self.key(surface, (612, 512, 130, 48), "PLAY", pygame.K_SPACE,
                 lit=g.running > 0)
        for x, label, value in ((470, "SCORE", g.scores[g.now]),
                                (640, "ATTEMPTS", min(5, g.tries[g.now]
                                                      + (g.state != "over")
                                                      ))):
            pygame.draw.rect(surface, WHITE, (x, 584, 80, 36))
            self.text(surface, str(value), (x + 40, 603), 26, BLACK)
            self.text(surface, label, (x + 40, 636), 14)
        for i, score in enumerate(g.scores):
            y = 230 + i * 100
            self.text(surface, play.name(i).upper(), (980, y), 22,
                      YELLOW if i == g.now else WHITE)
            self.text(surface, f"{score}    {'I' * g.tries[i]}",
                      (980, y + 32), 26)

    # ---- the new games ---------------------------------------------------
    def modern(self, surface, play) -> None:
        g, scale = play.game, 1.25
        center = (330, 404)
        self.dartboard(surface, center, scale)

        def spot(x, y): return center[0] + x * scale, center[1] - y * scale
        aim = spot(*middle(play.target))
        pygame.draw.circle(surface, CYAN, aim, 13, 4)
        for i, (_, x, y) in enumerate(g.turn):
            far = max(1.0, math.hypot(x, y) / 195)
            place = spot(x / far, y / far)
            pygame.draw.circle(surface, BLACK, place, 9)
            pygame.draw.circle(surface, YELLOW, place, 7)
        if g.aim:
            across = aim[0] + (g.place() * REACH if g.aim == "side"
                               else g.x) * scale
            pygame.draw.line(surface, YELLOW, (across, aim[1] - 80),
                             (across, aim[1] + 80), 3)
            if g.aim == "height":
                y = aim[1] - g.place() * REACH * scale
                pygame.draw.line(surface, YELLOW, (aim[0] - 80, y),
                                 (aim[0] + 80, y), 3)
        self.text(surface, "TARGET", (690, 170), 20)
        self.text(surface, short(play.target), (690, 210), 44, CYAN)
        for i in range(min(g.darts, 10)):    # the darts in your hand
            x = 650 + i % 5 * 24
            y = 256 + i // 5 * 40
            pygame.draw.line(surface, YELLOW, (x, y), (x, y + 24), 4)
        self.key(surface, (610, 560, 160, 70), "THROW", pygame.K_RETURN,
                 lit=bool(g.aim), size=24)
        if g.practice:
            self.text(surface, "HITS", (960, 200), 26)
            self.segments_at(surface, (960, 270), str(g.good), 44, RED)
            return
        for i, left in enumerate(g.left):
            x = 880 + i * 160
            self.text(surface, play.name(i).replace("The c", "c").upper(),
                      (x, 170), 19, YELLOW if i == g.now else WHITE)
            if g.kind == "clock":
                left = min(left + 1, 21)
                text = "B" if left == 21 else str(left)
            else:
                text = str(left)
            self.segments_at(surface, (x, 232), text, 26, RED)
            if g.kind != "cricket":
                continue
            for j, number in enumerate(CRICKET):
                y = 310 + j * 48
                for k in range(3):
                    self.lamp(surface, (x - 30 + k * 30, y),
                              k < g.marks[i][number], RED, 10)
        if g.kind == "cricket":
            for j, number in enumerate(CRICKET):
                self.text(surface, "BULL" if number == BULL else str(number),
                          (960, 310 + j * 48), 18)


def draw_icon(big: pygame.Surface) -> None:
    board = Board.__new__(Board)
    board.contrast = False
    center = (512, 512)
    pygame.draw.circle(big, (14, 14, 16), center, 512)
    board.ring(big, center, 50, 480, (NIGHT, CREAM))
    board.ring(big, center, 270, 320, (WARM, LEAF))
    board.ring(big, center, 430, 480, (WARM, LEAF))
    pygame.draw.circle(big, LEAF, center, 90)
    pygame.draw.circle(big, RED, center, 50)
