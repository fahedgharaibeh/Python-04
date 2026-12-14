#!/usr/bin/env python3

def fmt(val):
    return int(val) if val.is_integer() else val

first = float(input("Give me the first number: "))
second = float(input("Give me the second number: "))

print("Thank you!")
print(f"{fmt(first)} + {fmt(second)} = {fmt(first + second)}")
print(f"{fmt(first)} - {fmt(second)} = {fmt(first - second)}")
print(f"{fmt(first)} / {fmt(second)} = {fmt(first / second)}")
print(f"{fmt(first)} * {fmt(second)} = {fmt(first * second)}")