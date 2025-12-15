"""
Differential Power Analysis (DPA) Attack
This script performs a simple DPA attack
on simulated AES power traces.
"""

import numpy as np
from Crypto.Random import get_random_bytes
from core.aes_trace_generator import (
    generate_plaintexts,
    generate_power_traces,
    hamming_weight,
    SBOX
)

NUM_TRACES = 50

def dpa_attack(traces, plaintexts):
    """
    Perform DPA on first key byte
    """
    correlations = []

    for key_guess in range(256):
        hypothetical_leakage = []

        for pt in plaintexts:
            intermediate = pt[0] ^ key_guess
            sbox_out = SBOX[intermediate % len(SBOX)]
            hypothetical_leakage.append(hamming_weight(sbox_out))

        corr = np.corrcoef(traces, hypothetical_leakage)[0, 1]
        correlations.append(corr)

    return correlations

if __name__ == "__main__":
    key = get_random_bytes(16)
    plaintexts = generate_plaintexts(NUM_TRACES)
    traces = generate_power_traces(key, plaintexts)

    correlations = dpa_attack(traces, plaintexts)

    guessed_key = np.argmax(np.abs(correlations))
    print("Actual key byte  :", key[0])
    print("Guessed key byte :", guessed_key)
