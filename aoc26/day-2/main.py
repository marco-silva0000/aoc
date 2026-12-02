import os
from structlog import get_logger
import pytest

log = get_logger()

from .part1 import part1
from .part2 import part2


def parse(data: str):
    # current_dir = os.path.dirname(os.path.abspath(__file__))
    lines = data.splitlines()
    values_list = []
    for line in lines:
        values_list.append(line)
    return values_list


def get_data():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    f = open(f"{current_dir}/input.txt")
    data = f.read()
    f.close()
    return data


if __name__ == "__main__":
    data = get_data()
    parsed_data = parse(data)
    print(part1(parsed_data))
    print(part2(parsed_data))


def run_part1(parsed_data):
    print(part1(parsed_data))


def run_part2(parsed_data):
    print(part2(parsed_data))


def test_part1():
    data = """obbvb"""
    parsed_data = parse(data)
    log.debug(parsed_data)
    result = part1(parsed_data, waypoints="roygbv")
    assert result == "16"

def test1_part1():
    data = """roygbv"""
    parsed_data = parse(data)
    log.debug(parsed_data)
    result = part1(parsed_data, waypoints="roygbv")
    assert result == "11"

def test2_part1():
    data = """vbgyor"""
    parsed_data = parse(data)
    log.debug(parsed_data)
    result = part1(parsed_data, waypoints="roygbv")
    assert result == "30"

def test3_part1():
    data = """vvvvvv"""
    parsed_data = parse(data)
    log.debug(parsed_data)
    result = part1(parsed_data, waypoints="roygbv")
    assert result == "35"

def test_part2():
    data = """rybryb"""
    parsed_data = parse(data)
    log.debug(parsed_data)
    result = part2(parsed_data, waypoints="roygbv")
    assert result == "32"

def test1_part2():
    data = """rvvvbg"""
    parsed_data = parse(data)
    log.debug(parsed_data)
    result = part2(parsed_data, waypoints="roygbv")
    assert result == "33"

def test2_part2():
    data = """groovyyoyo"""
    parsed_data = parse(data)
    log.debug(parsed_data)
    result = part2(parsed_data, waypoints="roygbv")
    assert result == "55"

def test3_part2():
    data = """vvvvvv"""
    parsed_data = parse(data)
    log.debug(parsed_data)
    result = part1(parsed_data, waypoints="roygbv")
    assert result == "35"
