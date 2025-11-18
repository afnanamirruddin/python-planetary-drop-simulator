# Planetary drop simulator

[![tests](https://github.com/afnanamirruddin/python-planetary-drop-simulator/actions/workflows/tests.yml/badge.svg)](https://github.com/afnanamirruddin/python-planetary-drop-simulator/actions/workflows/tests.yml)
[![Open planetary_drop_simulator.ipynb in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/afnanamirruddin/python-planetary-drop-simulator/blob/main/planetary_drop_simulator.ipynb)

A nested-loop exercise in physics. A ball is dropped on three planets with different gravity. For each planet the program tabulates how far the ball has fallen after each second, how far it fell in that second, and whether it has passed 0.15 km.

## Formula

*d = ½ g t²*, with *g* in ft/s² and *t* in seconds, gives feet. Dividing by 3280.84 gives kilometres.

| Column | Meaning |
|---|---|
| Time (s) | t = 0, 1, 2, 3, 4, 5 |
| Interval (km) | total at t minus total at t - 1 |
| Total (km) | ½ g t² / 3280.84 |
| Status | *Below 0.15 km* if total < 0.15, else *0.15 km reached* |

## Sample run

```text
Planet: Earth
Gravity: 32
Time (s)  Interval (km)     Total (km)      Status
0         0.000             0.000           Below 0.15 km
1         0.005             0.005           Below 0.15 km
2         0.015             0.020           Below 0.15 km
3         0.024             0.044           Below 0.15 km
4         0.034             0.078           Below 0.15 km
5         0.044             0.122           Below 0.15 km
Planet: Mars
Gravity: 12.2
Time (s)  Interval (km)     Total (km)      Status
0         0.000             0.000           Below 0.15 km
1         0.002             0.002           Below 0.15 km
2         0.006             0.007           Below 0.15 km
3         0.009             0.017           Below 0.15 km
4         0.013             0.030           Below 0.15 km
5         0.017             0.046           Below 0.15 km
Planet: Jupiter
Gravity: 81.3
Time (s)  Interval (km)     Total (km)      Status
0         0.000             0.000           Below 0.15 km
1         0.012             0.012           Below 0.15 km
2         0.037             0.050           Below 0.15 km
3         0.062             0.112           Below 0.15 km
4         0.087             0.198           0.15 km reached
5         0.112             0.310           0.15 km reached
```

## Worked check

Jupiter, *g* = 81.3, *t* = 4: ½ × 81.3 × 16 = 650.4 ft, and 650.4 / 3280.84 = 0.198 km, so the status turns to *0.15 km reached*. At *t* = 3 the total is 365.85 ft = 0.112 km, so the interval at *t* = 4 is 0.198 − 0.112 = 0.087 km (from unrounded values). Earth only reaches 400 ft = 0.122 km by *t* = 5 and never reaches the milestone.

## Design

| Input | Process | Output |
|---|---|---|
| planet name and gravity, three times | outer `for` per planet; inner `for` over t; running total and previous total | one table per planet |

## Test cases

| ID | Input | Expected |
|---|---|---|
| PD-01 | Earth 32 | t = 1 total 0.005; t = 5 total 0.122, still *Below 0.15 km* |
| PD-02 | Jupiter 81.3 | t = 3 below; t = 4 interval 0.087, total 0.198, *0.15 km reached* |
| PD-03 | Mars 12.2 | t = 5 total 0.046 |
| PD-04 | any planet | t = 0 row is 0.000 / 0.000 |
| PD-05 | three planets | three tables of six rows each |
| PD-06 | g = 39.3701 (total just reaches 0.15 km at t = 5) | *0.15 km reached* at t = 5, below at t = 4 |

## Limitations

- Air resistance is ignored, as in the free-fall formula.
- A non-numeric gravity raises `ValueError`.

## Run it

**In the browser:** click the Colab badge above, then run the code cell and answer the prompts.

**On your computer** (Python 3.8 or later):

```bash
pip install notebook
jupyter notebook planetary_drop_simulator.ipynb
```

Open `planetary_drop_simulator.ipynb`, run the code cell and type your answers when asked.

## Tests

The tests run each notebook's code with scripted keyboard input and check what it prints.

```bash
pip install -r requirements-dev.txt
pytest -q
```

GitHub Actions runs the same tests on every push.

## License

© Afnan Amirruddin. All rights reserved. Shared for viewing and learning.
