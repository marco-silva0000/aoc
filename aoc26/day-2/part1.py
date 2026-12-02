from typing import List, Set, Dict, Tuple, Optional, Union, Iterable
import contextvars
import logging
import math
import structlog
from dataclasses import dataclass
from itertools import cycle
from enum import Enum, StrEnum
import networkx as nx

logger = structlog.get_logger()


def part1(values_list, waypoints="roygbv") -> str:
    from structlog import get_logger

    ctx = contextvars.copy_context()
    logging_ctx_value = None
    for var, value in ctx.items():
        if var.name == "logging":
            logging_ctx_value = value
    structlog.configure(
        wrapper_class=structlog.make_filtering_bound_logger(logging_ctx_value),
    )

    log = get_logger()
    log.info("day 2 part1")
    G = nx.DiGraph()
    double_waypoints = 2*waypoints
    for i, val in enumerate(double_waypoints):
        G.add_edge(val, val, weight=len(waypoints))
        for j, val2 in enumerate(double_waypoints[i+1:]):
            G.add_edge(val, val2, weight=j+1)

    result = []
    enumeration = enumerate(values_list)
    current = "r"
    for index, values in enumerate(values_list):
        structlog.contextvars.bind_contextvars(
            iteration=index,
        )
        for value in values:
            print(value)
            result.append(G[current][value]["weight"])
            current = value
    print(result)
    print(sum(result))
    return f"{sum(result)}"
