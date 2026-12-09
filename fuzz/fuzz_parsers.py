"""Coverage-guided fuzz harness (Atheris) for the SDK's response parsers.

Not part of the test suite. Run it by hand or from a fuzzing service:

    pip install atheris
    python fuzz/fuzz_parsers.py -max_total_time=60
"""

from __future__ import annotations

import json
import sys

import atheris  # type: ignore[import-not-found]

with atheris.instrument_imports():
    from lakshyapocketlab_hello._core import parse_retry_after
    from lakshyapocketlab_hello.errors import parse_error_body


def test_one_input(data: bytes) -> None:
    fdp = atheris.FuzzedDataProvider(data)
    text = fdp.ConsumeUnicodeNoSurrogates(len(data))

    # Retry-After header: any string must give None or a non-negative number.
    result = parse_retry_after(text)
    assert result is None or result >= 0.0

    # Error body: any JSON value must normalise to the fixed set of keys.
    try:
        body = json.loads(text)
    except ValueError:
        body = text
    out = parse_error_body(body, "status")
    assert isinstance(out["message"], str)


if __name__ == "__main__":
    atheris.Setup(sys.argv, test_one_input)
    atheris.Fuzz()
