from collections import Counter

S = input()
T = input()

if Counter(T) - Counter(S):
    print("NEED FIX")
else:
    print("OK")