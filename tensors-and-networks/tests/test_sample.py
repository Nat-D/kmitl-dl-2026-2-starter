"""Sample tests for Homework 1: tensors and first networks.

From the folder `tensors-and-networks/`, run

    python tests/test_sample.py

or, if you have pytest, `python -m pytest tests`.

For each function there is one easy case: what kind of value comes back, its
shape, and its numbers. These tests are only a check that you can run
yourself. They are not the tests that decide the mark.
"""

import importlib.util
import pathlib
import sys

FOLDER = pathlib.Path(__file__).resolve().parent.parent


def load(file_name, function_name):
    """The function `function_name` of the file `file_name` in the homework's folder."""
    spec = importlib.util.spec_from_file_location(file_name.removesuffix(".py"), FOLDER / file_name)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return getattr(module, function_name)


def plain(value):
    """Tuples and tensors as plain lists."""
    if hasattr(value, "tolist"):
        value = value.tolist()
    if isinstance(value, (list, tuple)):
        return [plain(item) for item in value]
    return value


def is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def check_numbers(got, length):
    assert isinstance(got, list), f"expected a list, got {type(got).__name__}"
    assert len(got) == length, f"expected {length} values, got {len(got)}"
    assert all(is_number(v) for v in got), f"expected numbers only, got {got}"


def test_relu():
    got = plain(load("relu.py", "relu")([-1.5, 2.0, 0.0]))
    check_numbers(got, 3)
    assert got == [0.0, 2.0, 0.0], f"relu([-1.5, 2.0, 0.0]) returned {got}"


def test_sigmoid():
    got = plain(load("sigmoid.py", "sigmoid")([0.0, 4.0]))
    check_numbers(got, 2)
    assert got == [0.5, 0.982], f"sigmoid([0.0, 4.0]) returned {got}"


def test_dense():
    x, W, b = [1.0, 2.0], [[1.0, 1.0], [0.0, -1.0], [2.0, 0.5]], [0.5, 0.0, -1.0]
    got = plain(load("dense.py", "dense")(x, W, b))
    check_numbers(got, 3)  # one output for each neuron
    assert got == [3.5, -2.0, 2.0], f"dense returned {got}"


def test_one_hot():
    got = plain(load("one-hot.py", "one_hot")([0, 4], 5))
    assert isinstance(got, list) and len(got) == 2, f"expected 2 rows, got {got}"
    for row in got:
        check_numbers(row, 5)  # one number for each class
    rows = [[1.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0, 1.0]]
    assert got == rows, f"one_hot([0, 4], 5) returned {got}"


if __name__ == "__main__":
    failed = 0
    for name, test in list(globals().items()):
        if not name.startswith("test_"):
            continue
        try:
            test()
            print(f"ok       {name}")
        except NotImplementedError:
            failed += 1
            print(f"to do    {name}: the function is not written yet")
        except Exception as error:
            failed += 1
            print(f"FAILED   {name}: {type(error).__name__}: {error}")
    sys.exit(1 if failed else 0)
