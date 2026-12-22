"""
Problem: Q0.84 - Repeated Number Triangle Pattern
Category: Math
Difficulty: Beginner
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-22
Language: python
"""

n=int(input())
for i in range (1,n+1):
  for j in range(i):
    print(i,end="")
  print()
