"""Helper functions for GEOSCI/ATM OCN 353: Programming for Earth Scientists.

Import them at the top of a lecture notebook with:

    from geosci353 import check

Don't edit this file! Your changes would cause conflicts
the next time you pull updates from the course repository.
"""
import math


def check(label, got, expected, hint=""):
    """Compare an answer to the expected value and print a short message.

    Parameters
    ----------
    label : str
        Name of the answer being checked, shown in the message.
    got : any
        The value your code produced.
    expected : any
        The correct value.
    hint : str, optional
        Advice printed if the answer is not correct yet.

    Notes
    -----
    If `expected` is a float, any number within a relative tolerance of
    1e-5 counts as correct, so small rounding differences don't matter.
    For every other type, `got` must be equal to `expected` and of the same
    type. For example, 115.0 is not accepted when the answer is the int 115.
    """
    numbers = (int, float)
    if (isinstance(expected, float) and isinstance(got, numbers)
            and not isinstance(got, bool)):
        ok = math.isclose(got, expected, rel_tol=1e-5, abs_tol=1e-9)
    else:
        ok = (got == expected) and (type(got) == type(expected))
    if ok:
        print(f"  Correct:  {label}")
    else:
        print(f"  Not yet:  {label}. Your value is {got!r}. {hint}")