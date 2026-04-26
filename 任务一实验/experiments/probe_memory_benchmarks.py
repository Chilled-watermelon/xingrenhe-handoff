#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Probe whether target memory benchmarks can be loaded with Hugging Face datasets.

This script is intentionally lightweight: it checks builder metadata first, then
tries to load a tiny sample and prints the row schema or the exception summary.
"""

from __future__ import annotations

import traceback
from dataclasses import dataclass

from datasets import load_dataset, load_dataset_builder  # type: ignore


@dataclass(frozen=True)
class Candidate:
    name: str
    config: str | None = None
    split: str = "train[:1]"


CANDIDATES = [
    Candidate("xiaowu0162/longmemeval-cleaned"),
    Candidate("xiaowu0162/longmemeval"),
    Candidate("Percena/locomo-mc10"),
    Candidate("alireza7/LaMP-QA", config="Society_and_Culture"),
]


def summarize_exception(exc: Exception) -> str:
    lines = traceback.format_exception_only(type(exc), exc)
    return " ".join(line.strip() for line in lines if line.strip())


def main() -> None:
    for item in CANDIDATES:
        print("=" * 80)
        print(f"name   : {item.name}")
        print(f"config : {item.config or '<none>'}")
        print(f"split  : {item.split}")

        try:
            builder = load_dataset_builder(item.name, item.config)
            configs = sorted(builder.builder_configs.keys())
            print(f"builder : OK ({builder.__class__.__name__})")
            print(f"configs : {configs[:10]}")
        except Exception as exc:
            print(f"builder : FAIL {summarize_exception(exc)}")
            continue

        try:
            ds = load_dataset(item.name, item.config, split=item.split)
            row = ds[0]
            print("sample  : OK")
            print(f"keys    : {sorted(row.keys())}")
        except Exception as exc:
            print(f"sample  : FAIL {summarize_exception(exc)}")


if __name__ == "__main__":
    main()
