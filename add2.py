#!/usr/bin/env python3
import argparse

def add(a, b):
    """Return the sum of two integers."""
    return a + b

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Add two integers")
    p.add_argument("a", type=int)
    p.add_argument("b", type=int)
    n = p.parse_args()
    print(add(n.a, n.b))
