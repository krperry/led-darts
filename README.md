# LED Darts

Darts for blind and sighted players. The original game plays like Safari and
Darts by Tiger, a small white box of about 1980: six lights behind a card, and
one button. The light runs, and where it stops is your score.

The extended games have a full dartboard with 20 numbers, doubles, triples and
the bull. You throw by ear or by eye, with three presses: 301, 501, cricket,
around the clock and practice.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-darts/releases/latest) and run it. You
do not need Python or an administrator password. The installer is not signed,
so Windows may warn about it. If there is no release yet, run it from the
source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

This plays like Safari and Darts by Tiger of about 1980: a small white box
with six lights behind a card. With the dart card it is a dartboard, and with
the safari card a hunt.

Hold Space for a second or two, and let go. The light runs, and where it stops
is your score. A short press works too: then the light runs for one second.

Darts: the bullseye is 50 points. The first player above 90 wins at once. If
nobody gets there in five attempts, the most points win.

Safari: the lion is 20 points, the giraffe and the zebra 10 each. The elephant
gets away. The evil spirit takes 10 points and the quicksand 20. The most
points after five attempts win.

One to four people can play, or you and the computer. On the handheld you
turned two small dials for the score and the attempts. Here they turn by
themselves.

Where the light stops is chance. Skill does not help here, but it does in the
new games.

| Key | What it does |
|---|---|
| Space or Enter | PLAY: hold it and let go, or just press |
| W | Whose turn it is |
| P | All points |
| L | The last light |
| C | What is on the card |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is original or extended.

### The original games

- **The original game:** the dart card; above 90 points wins
- **Safari:** the other card, with animals and quicksand

Options:

- **Players:** you and the computer; 1; 2; 3; 4. At first you and the
  computer. In the original: you and the computer, or one to four people.
- **Computer speed:** slow; regular; fast. At first regular. The pause before
  the computer throws.

### The extended games

- **301:** from 301 down to exactly zero
- **501:** the same from 501
- **Cricket:** close 20 to 15 and the bull
- **Around the clock:** 1 to 20 in order, and then the bull
- **301 for two:** two people at one keyboard
- **501 for two:** the same from 501
- **Cricket for two:** two people at one keyboard

Options:

- **Computer players:** easy; regular; hard. At first regular. How well the
  computer throws in the new games.
- **Finish:** on a double; on any number. At first on a double. In 301 and
  501: the last dart must be a double, or may be any number. The high scores
  are kept apart.
- **Swing of the mark:** slow; regular; fast. At first regular. How fast you
  must aim.
- **Shaking hand:** off; small; large. At first off. Off: only your presses
  decide. Small and large add chance.
- **Help to finish:** on or off. At first off. H and W then tell how to come
  to zero.
- **Computer speed:** slow; regular; fast. At first regular. The pause before
  the computer throws.
- **Practice:** Doubles; Triples; The bull.

## How to play the extended games

Here you throw three darts a turn at a full board with 20 numbers. The thin
outer ring counts double, the thin ring half way counts triple. The bull in
the middle is 50, and the ring around it 25.

Choose a target. Left and Right go around the board, Up goes out to the double
and Down in to the triple and the bull. Or type it: S, D or T for single,
double or triple, a number, or B for the bull.

Enter begins to aim. A mark swings from left to right, and its tone gets
higher near the middle. A bell rings right over the target: press Enter then.
After that a mark goes from low to high. Press Enter at the bell again, and
the dart flies.

The bell always comes at the same time after you start, so you can learn the
rhythm. If you miss, the game tells to which side. Delete cancels, and the
dart stays in your hand. The option Shaking hand adds chance; without it, only
you decide.

301 and 501 count down to exactly zero, and the last dart must be a double or
the bull. If you go below, or to one, you are bust: your turn ends and its
points come back. An option allows any last dart.

Cricket uses 20 to 15 and the bull. Three marks close a number; a double is
two marks and a triple three. More hits are points until the others close it
too. Close all and have the most points.

Around the clock: hit 1, 2, 3 and so on to 20, and then the bull. Any ring
counts.

| Key | What it does |
|---|---|
| Left and Right Arrow | The next number around the board |
| Up and Down Arrow | Out to the double, in to the bull |
| S, D, T | Single, double, triple |
| 0 to 9 | Type a number |
| B | The bull, then the ring around it |
| Enter or Space | Aim, stop the mark, and throw |
| Delete | Stop aiming, and keep the dart |
| W | Whose turn it is, and the target |
| P | All scores |
| L | The last dart |
| M | The marks in cricket |
| H | How to finish, if the help is on |

## Practice

Practice is in Options, when Game type is extended.

- **Doubles:** ten darts at doubles that change
- **Triples:** ten darts at triples
- **The bull:** ten darts at the middle

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original game

| Control | What it does |
| --- | --- |
| A | PLAY: hold it and let go, or just press. |
| X | Whose turn it is. |
| Y | All points. |
| Left bumper | The last light. |
| Right bumper | What is on the card. |

### The new games

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | The next number around the board. |
| Directional pad or left stick, up and down | Out to the double, in to the bull. |
| A | Aim, stop the mark, and throw. |
| B | Stop aiming, and keep the dart. |
| X | The bull, then the ring around it. |
| Y | How to finish, if the help is on. |
| Left bumper | Whose turn it is, and the target. |
| Right bumper | All scores. |
| Left trigger | The last dart. |
| Right trigger | The marks in cricket. |
| Right stick, left and right | Choose a character. Press the stick to type it. Type a number. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Single; Double; Triple. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Darts`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech. Then it plays like the handheld.
- Game sounds: on or off. These are all the other sounds in a game. The
  handheld made none, so in the original game there are none.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDDartsSetup-<version>.exe` with Inno Setup 6. If Inno Setup is
not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `classic.py`: the six lights of the original
- `board.py`: the dartboard, and ways to finish
- `game.py`: aiming, all new games and the computer
- `handheld.py`: keys, words and sounds of the original
- `tables.py`: keys, words and sounds of the new games
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `tablesounds.py`: sounds that several games share
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Darts is open source under the [MIT License](LICENSE). It is by Ken Perry
and builds on [LED Baseball](https://github.com/krperry/led-baseball) and [LED
Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Tiger, and contains no part
of its programs, manuals or artwork.
