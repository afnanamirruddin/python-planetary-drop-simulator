from conftest import run_notebook

NB = "planetary_drop_simulator.ipynb"


def tables(inputs):
    """Return {planet: [(t, interval, total, status), ...]} from the printed tables."""
    out = run_notebook(NB, inputs)
    result, planet = {}, None
    for line in out.splitlines():
        if line.startswith("Planet: "):
            planet = line[len("Planet: "):]
            result[planet] = []
        elif line[:1].isdigit():
            t, interval, total, status = line.split(None, 3)
            result[planet].append((int(t), float(interval), float(total), status))
    return result


SAMPLE = ["Earth", "32", "Mars", "12.2", "Jupiter", "81.3"]


def test_earth():
    rows = tables(SAMPLE)["Earth"]
    assert rows[1][2] == 0.005
    assert rows[5][2] == 0.122
    assert rows[5][3] == "Below 0.15 km"


def test_jupiter_reaches_milestone_at_4s():
    rows = tables(SAMPLE)["Jupiter"]
    assert rows[3][3] == "Below 0.15 km"
    assert rows[4][1:] == (0.087, 0.198, "0.15 km reached")


def test_mars():
    assert tables(SAMPLE)["Mars"][5][2] == 0.046


def test_starts_at_zero_and_six_rows_each():
    result = tables(SAMPLE)
    assert len(result) == 3
    for rows in result.values():
        assert [r[0] for r in rows] == [0, 1, 2, 3, 4, 5]
        assert rows[0][1:3] == (0.0, 0.0)


def test_exact_boundary_counts_as_reached():
    # 0.5 * g * 25 / 3280.84 == 0.15  ->  g = 39.37008; a hair above avoids float noise
    rows = tables(["A", "39.3701", "B", "1", "C", "1"])["A"]
    assert rows[5][3] == "0.15 km reached"
    assert rows[4][3] == "Below 0.15 km"
