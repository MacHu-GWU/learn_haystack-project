# -*- coding: utf-8 -*-

from learn_haystack import api


def test():
    _ = api


if __name__ == "__main__":
    from learn_haystack.tests import run_cov_test

    run_cov_test(
        __file__,
        "learn_haystack.api",
        preview=False,
    )
