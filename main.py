#!/usr/bin/env python3
import os
p = "/output/entry.txt"
os.makedirs(os.path.dirname(p), exist_ok=True)
sentence = "Add a daily check-in streak bonus that mints a unique badge when a player checks in five consecutive days, and surface the streak on the quest card so players return each day to complete it."
with open(p, "w", encoding="utf-8") as f:
    f.write(sentence)
