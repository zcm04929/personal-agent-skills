"""Acceptance cases use synthetic inputs and independently declared outcomes."""

import csv

import pytest

from replay import ReplayResult, replay


@pytest.fixture
def capture(tmp_path):
    def write(values, *, header="sequence"):
        path = tmp_path / "synthetic_capture.csv"
        with path.open("w", encoding="utf-8", newline="") as output:
            writer = csv.writer(output)
            writer.writerow([header])
            writer.writerows([value] for value in values)
        return path

    return write


@pytest.mark.parametrize(
    ("start", "count", "values", "expected"),
    [
        pytest.param(10, 4, [10, 11, 12, 13], ReplayResult((), (), (), ()), id="complete"),
        pytest.param(10, 4, [10, 13], ReplayResult((11, 12), (), (), ()), id="loss"),
        pytest.param(10, 4, [10, 13, 11, 13], ReplayResult((12,), (13,), (11,), ()), id="late-and-repeat"),
        pytest.param(65534, 4, [65534, 0, 0, 65535], ReplayResult((1,), (0,), (65535,), ()), id="16-bit-wrap"),
        pytest.param(10, 4, [10, "", "无效", 14], ReplayResult((11, 12, 13), (), (), (3, 4, 5)), id="bad-rows"),
        pytest.param(20, 2, [], ReplayResult((20, 21), (), (), ()), id="empty-capture"),
    ],
)
def test_replay(capture, start, count, values, expected):
    assert replay(capture(values), start=start, count=count) == expected


def test_wrong_schema(capture):
    with pytest.raises(ValueError, match="column named sequence"):
        replay(capture([7], header="seconds"), start=7, count=1)


@pytest.mark.parametrize(("start", "count"), [(-1, 1), (65536, 1), (0, 65537)])
def test_invalid_window(capture, start, count):
    with pytest.raises(ValueError, match="invalid 16-bit sequence window"):
        replay(capture([]), start=start, count=count)
