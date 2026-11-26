"""Lightweight environment checks that run offline on the CPU."""

import sys


def test_supported_python_version() -> None:
    assert sys.version_info >= (3, 11), "Python 3.11 or newer is required."


def test_numpy_array_operation() -> None:
    import numpy as np

    values = np.array([1, 2, 3], dtype=np.int64)
    np.testing.assert_array_equal(values + 1, np.array([2, 3, 4], dtype=np.int64))


def test_pytorch_cpu_tensor_operation() -> None:
    import torch

    values = torch.tensor([1.0, 2.0, 3.0], device="cpu")
    expected = torch.tensor([2.0, 3.0, 4.0], device="cpu")
    assert values.device.type == "cpu"
    torch.testing.assert_close(values + 1, expected)
