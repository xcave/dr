#!/usr/bin/env python3
"""Recover the master key from mnemonic shares. Stdlib only — no pip, no network.

Usage:  python3 recover.py
Enter shares one per line (words separated by single spaces).
Blank line = done. Prints the master key as hex.

Then:   gpg -d <bundle>.gpg | tar xzf - -C restore/   (paste the hex as passphrase)
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])  # find vendored shamir_mnemonic beside this file

from shamir_mnemonic import combine_mnemonics, MnemonicError

shares = []
while True:
    try:
        line = input(f"share {len(shares) + 1} (blank when done): ").strip().lower()
    except EOFError:
        break
    if not line:
        break
    shares.append(" ".join(line.split()))  # normalize whitespace

if not shares:
    sys.exit("no shares entered")
try:
    print("MASTER_HEX:", combine_mnemonics(shares).hex())
except MnemonicError as e:
    sys.exit(f"FAILED: {e}\n(check each word against the paper; you need 2 of 3 shares)")
