"""The board, the rules of all games, aiming, and all of it with keys."""
import math

import pygame
import pytest
from helpers import make_app, run_for

from board import (BULL, MISS, NUMBERS, finish, hit, middle, name, worth)
from classic import CARDS, Lights
from game import CLOCK, CRICKET, REACH, SWEEP, Darts
from main import App
from players import OVER

ALL = [(n, t) for n in NUMBERS for t in (1, 2, 3)] + [(BULL, 1), (BULL, 2)]


# ---- the board -------------------------------------------------------------
def test_every_target_is_where_it_should_be():
    assert sorted(NUMBERS) == list(range(1, 21))
    for target in ALL:
        assert hit(*middle(target)) == target
    assert max(map(worth, ALL)) == 60 and worth((BULL, 2)) == 50
    assert hit(0, 171) == MISS and hit(0, 169) == (20, 2)
    assert hit(170, 0) == (6, 2) and hit(-170, 0) == (11, 2)
    assert hit(0, -150) == (3, 1)


def test_the_edges_of_the_numbers():
    def at(degrees, far=130):
        turn = math.radians(degrees)
        return hit(far * math.sin(turn), far * math.cos(turn))[0]
    assert (at(8.9), at(9.1), at(-8.9), at(-9.1)) == (20, 1, 20, 5)
    assert (at(359), at(351.1), at(350.9)) == (20, 20, 5)


@pytest.mark.parametrize("double", [True, False])
def test_finishing(double):
    for left in range(2, 181):
        for darts in (1, 2, 3):
            way = finish(left, darts, double)
            if way:
                assert sum(map(worth, way)) == left and len(way) <= darts
                assert way[-1][1] == 2 or not double
    can = [n for n in range(2, 181) if finish(n, 3)]
    # numbers that every player knows
    assert max(can) == 170
    assert [n for n in range(2, 170) if n not in can] == [
        159, 162, 163, 165, 166, 168, 169]
    assert finish(170, 3) == ((20, 3), (20, 3), (BULL, 2))
    assert finish(40, 3) == ((20, 2),)
    assert finish(180, 3, False) == ((20, 3),) * 3


# ---- the handheld ----------------------------------------------------------
def turn(game, seconds=1.2):
    game.press()
    game.update(seconds)
    game.let_go()
    game.update(0.02)


def test_the_light_runs_and_stops():
    game = Lights(players=1, computer=False)
    assert game.press() and not game.press()
    game.update(2)
    assert game.moving                           # as long as you hold it
    game.let_go()
    game.update(0.02)
    assert not game.moving and game.tries == [1]
    assert game.scores[0] == CARDS["darts"][game.light][1]
    game.press()                                 # a short press
    game.let_go()
    game.update(0.9)
    assert game.moving
    game.update(0.2)
    assert not game.moving


@pytest.mark.parametrize("card", CARDS)
def test_five_attempts_or_more_than_90(card):
    early = 0
    for seed in range(60):
        game = Lights(card, seed, 3, False)
        for _ in range(15):
            if game.state != OVER:
                turn(game)
        assert game.state == OVER
        winners = game.events[-1][1]
        assert game.scores[winners[0]] == max(game.scores)
        if game.tries != [5, 5, 5]:
            early += 1
            assert card == "darts" and max(game.scores) > 90
    assert (early > 0) == (card == "darts")


def test_all_lights_have_the_same_chance():
    game = Lights("safari", 5, 1, False)
    counts = [0] * 6
    for _ in range(1200):
        game.stop()
        counts[game.light] += 1
        game.state = "play"
    assert min(counts) > 150


# ---- the new games ---------------------------------------------------------
def land(game, *targets):
    for target in targets:
        game.throw(target, 0, 0)


def two(kind, **how):
    return Darts(kind, computer=-1, **how)


def test_301_and_the_double_at_the_end():
    game = two("301")
    land(game, (20, 3), (20, 3), (20, 3))
    assert game.left == [121, 301] and game.now == 1
    land(game, (1, 1), (1, 1), (1, 1))
    land(game, (20, 3), (11, 3), (14, 2))
    assert game.state == OVER and game.winner == 0
    assert game.thrown == [6, 3]


@pytest.mark.parametrize("left, darts", [
    (20, [(20, 3)]),                             # below zero
    (20, [(19, 1)]),                             # one left
    (20, [(20, 1)]),                             # zero without a double
    (40, [(10, 1), (20, 1), (20, 1)])])
def test_bust_gives_the_points_back(left, darts):
    game = two("301")
    game.left[0] = game.before = left
    land(game, *darts)
    assert game.left[0] == left and game.now == 1
    assert ("bust", 0, left) in game.events and game.darts == 3


def test_the_bull_is_a_double_and_any_finish():
    game = two("301")
    game.left[0] = game.before = 50
    land(game, (BULL, 2))
    assert game.winner == 0
    game = two("301", double=False)
    game.left[0] = game.before = 19
    land(game, (19, 1))
    assert game.winner == 0


def test_cricket():
    game = two("cricket")
    land(game, (20, 3), (20, 3), (5, 1))
    assert game.left == [60, 0] and game.marks[0][20] == 3
    land(game, (20, 1), (20, 3), (20, 1))
    assert game.left == [60, 0]                  # closed by both
    land(game, (20, 3), (19, 2), (19, 2))
    assert game.left == [79, 0]                  # one mark was too many
    for number in CRICKET:
        game.marks[1][number] = 3
    game.marks[1][BULL] = 2
    land(game, (BULL, 1))
    assert game.state != OVER                    # closed, but behind
    land(game, (18, 3), (18, 2))
    assert game.left[1] == 90 and game.winner == 1


def test_around_the_clock():
    game = two("clock")
    land(game, (1, 1), (2, 3), (4, 1))
    assert game.left == [2, 0]
    game.left[1] = 20
    land(game, (BULL, 1))
    assert game.winner == 1


@pytest.mark.parametrize("kind", ["301", "501", "cricket", "clock"])
@pytest.mark.parametrize("skill", [0, 2])
def test_the_computer_can_finish_every_game(kind, skill):
    game = Darts(kind, 7, players=2, computer=-1, skill=skill)
    for _ in range(4000):
        if game.state == OVER:
            break
        game.throw(game.choose(), game.dice.gauss(0, game.skill),
                   game.dice.gauss(0, game.skill))
    assert game.state == OVER


def test_a_better_computer_needs_fewer_darts():
    def darts(skill):
        total = 0
        for seed in range(8):
            game = Darts("301", seed, computer=-1, skill=skill)
            while game.state != OVER:
                game.throw(game.choose(), game.dice.gauss(0, game.skill),
                           game.dice.gauss(0, game.skill))
            total += max(game.thrown)
        return total
    assert darts(2) < darts(1) < darts(0)


# ---- aiming ----------------------------------------------------------------
def aim(game, target, first, second):
    """Press at these seconds after each mark starts."""
    game.press(target)
    game.update(first)
    game.press(target)
    game.update(second)
    game.press(target)


@pytest.mark.parametrize("sweep", SWEEP)
def test_the_middle_comes_after_half_a_sweep(sweep):
    game = two("301", sweep=sweep)
    half = SWEEP[sweep] / 2
    aim(game, (20, 3), half, half)
    assert game.turn[0][0] == (20, 3)
    aim(game, (20, 3), half + 2 * SWEEP[sweep], half)    # and again
    assert game.turn[1][0] == (20, 3)
    aim(game, (20, 1), 0.0, half)                # far to the left
    assert game.turn == [] and game.left[0] < 301 - 120


def test_the_same_presses_give_the_same_darts():
    for wobble in ("off", "large"):
        found = []
        for _ in range(2):
            game = two("501", seed=3, wobble=wobble)
            aim(game, (19, 3), 0.61, 0.77)
            aim(game, (BULL, 2), 0.7, 0.66)
            found.append(game.turn)
        assert found[0] == found[1]
    game = two("501", seed=9)
    aim(game, (19, 3), 0.61, 0.77)
    assert game.turn[0] == two_first(3)


def two_first(seed):
    """Without a shaking hand the seed does not matter."""
    game = two("501", seed=seed)
    aim(game, (19, 3), 0.61, 0.77)
    return game.turn[0]


def test_cancelling_keeps_the_dart():
    game = two("301")
    game.press((20, 1))
    game.update(0.5)
    assert game.cancel() and not game.cancel()
    assert game.darts == 3 and not game.turn and game.thrown == [0, 0]
    game.press((20, 1))
    assert game.place() == -1 and REACH > 0      # it starts again


def test_practice_counts_only_hits():
    for kind in ("doubles", "triples", "bull"):
        game = Darts(kind, 4)
        for i in range(10):
            game.throw(game.wanted, 0 if i % 2 else 55, 0)
        assert game.state == OVER and game.good == 5
        assert game.left == [0]


# ---- with sounds and keys ------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.set_option("Game type", "original")
    return app


def press_at_the_bell(app):
    """As a blind player does: wait for the bell, then press."""
    app.key(pygame.K_RETURN)
    for _ in range(2):
        before = len(app.played)
        for _ in range(400):
            run_for(app, 0.01, 0.01)
            if any(sound[1] == "middle" for sound in app.played[before:]):
                break
        else:
            raise AssertionError("no bell")
        app.key(pygame.K_RETURN)


@pytest.mark.parametrize("line", [*App.PLAYS])
def test_every_game_starts_asks_and_draws(app, line):
    app.actions()[line]()
    run_for(app, 1, 0.05)
    app.draw()
    for key in (pygame.K_UP, pygame.K_RIGHT, pygame.K_SPACE):
        app.key(key)
    run_for(app, 0.3, 0.05)
    app.draw()
    for key in (pygame.K_RETURN, pygame.K_RETURN):
        app.key(key)
        app.key_up(key)
        run_for(app, 0.3, 0.05)
        app.draw()
    run_for(app, 8, 0.05)
    for key in app.now.questions():
        app.key(key)
        assert len(app.spoken[-1]) > 4
    app.draw()
    app.key(pygame.K_ESCAPE)
    app.key(pygame.K_ESCAPE)
    assert app.page == "game"


def test_the_original_with_keys(app):
    app.start_play("The original game", 3)
    run_for(app, 1)
    app.key(pygame.K_SPACE)
    run_for(app, 1.5, 0.05)
    assert app.game.running > 1
    app.key_up(pygame.K_SPACE)
    run_for(app, 0.6, 0.05)
    assert app.game.tries == [1, 0]
    run_for(app, 5, 0.05)
    assert app.game.tries == [1, 1] and app.game.now == 0
    assert "The computer:" in app.spoken[-1]
    assert not any(sound[0] == "arcade" for sound in app.played)


def test_choosing_a_target(app):
    app.set_option("Game type", "extended")
    app.start_play("501", 3)
    run_for(app, 1)
    for keys, words in (([pygame.K_RIGHT], "1."), ([pygame.K_LEFT], "20."),
                        ([pygame.K_LEFT], "5."), ([pygame.K_UP], "Double 5."),
                        ([pygame.K_DOWN] * 2, "Triple 5."),
                        ([pygame.K_DOWN], "Outer bull."),
                        ([pygame.K_DOWN], "Bull."),
                        ([pygame.K_UP] * 2, "Triple 5."),
                        ([pygame.K_1, pygame.K_9], "Triple 19."),
                        ([pygame.K_s], "19."), ([pygame.K_b], "Bull."),
                        ([pygame.K_b], "Outer bull."),
                        ([pygame.K_d, pygame.K_1, pygame.K_6],
                         "Double 16.")):
        for key in keys:
            app.key(key)
        assert app.spoken[-1] == words
        run_for(app, 2)
    app.now.number = BULL
    app.key(pygame.K_LEFT)
    assert app.now.target[0] == BULL


def test_a_blind_player_can_hit_by_ear(app):
    app.set_option("Game type", "extended")
    app.start_play("501", 3)
    run_for(app, 1)
    app.key(pygame.K_t)
    for _ in range(3):
        press_at_the_bell(app)
        run_for(app, 1)
    assert app.game.left[0] == 501 - 180
    assert "Triple 20." in " ".join(app.spoken)


def test_a_miss_tells_the_side(app):
    app.set_option("Game type", "extended")
    app.start_play("301 for two", 3)
    run_for(app, 1)
    app.game.press((20, 1))
    app.game.update(0.1)
    app.game.press((20, 1))
    app.game.update(0.7)
    app.key(pygame.K_RETURN)
    run_for(app, 1)
    assert "too far left" in app.spoken[-1]


def test_leaving_the_window_keeps_the_dart(app):
    app.set_option("Game type", "extended")
    app.start_play("301", 3)
    run_for(app, 1)
    app.key(pygame.K_RETURN)
    run_for(app, 0.5)
    app.key(pygame.K_ESCAPE)
    assert not app.game.aim and app.game.darts == 3


def test_the_help_to_finish_is_an_option(app):
    app.set_option("Game type", "extended")
    app.start_play("301", 3)
    app.game.left[0] = 100
    app.key(pygame.K_h)
    assert "is off" in app.spoken[-1]
    app.set_option("Help to finish", "on")
    app.key(pygame.K_h)
    assert app.spoken[-1] == "100: triple 20, double 20."
    app.key(pygame.K_w)
    assert "Finish 100" in app.spoken[-1]


def test_records_of_the_presets_are_separate(app):
    app.set_option("Game type", "extended")
    for finish_, kept in (("on a double", "301"),
                          ("on any number", "301 any")):
        app.set_option("Finish", finish_)
        app.start_play("301", 3)
        app.game.left[0] = app.game.before = 40
        app.game.throw((20, 2), 0, 0)
        run_for(app, 2)
        assert app.records[kept] == 1
    assert len(app.records) == 2
    assert CLOCK[-1] == BULL and name(MISS) == "no score"
