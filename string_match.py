#!/usr/bin/env python3
"""String matching — KMP, Rabin-Karp, Boyer-Moore algorithms."""
import sys
def kmp(text, pattern):
    lps = [0]*len(pattern); j = 0
    for i in range(1, len(pattern)):
        while j and pattern[i] != pattern[j]: j = lps[j-1]
        if pattern[i] == pattern[j]: j += 1
        lps[i] = j
    results = []; j = 0
    for i in range(len(text)):
        while j and text[i] != pattern[j]: j = lps[j-1]
        if text[i] == pattern[j]: j += 1
        if j == len(pattern): results.append(i-j+1); j = lps[j-1]
    return results
def rabin_karp(text, pattern, base=256, mod=101):
    n, m = len(text), len(pattern); results = []
    if m > n: return results
    ph = th = 0; h = pow(base, m-1, mod)
    for i in range(m): ph = (base*ph + ord(pattern[i])) % mod; th = (base*th + ord(text[i])) % mod
    for i in range(n-m+1):
        if ph == th and text[i:i+m] == pattern: results.append(i)
        if i < n-m: th = (base*(th - ord(text[i])*h) + ord(text[i+m])) % mod
    return results
def cli():
    text = sys.argv[1] if len(sys.argv)>1 else "ababcababcabc"
    pat = sys.argv[2] if len(sys.argv)>2 else "abc"
    print(f"  Text: {text[:60]}"); print(f"  Pattern: {pat}")
    print(f"  KMP:        {kmp(text, pat)}")
    print(f"  Rabin-Karp: {rabin_karp(text, pat)}")
if __name__=="__main__": cli()
