#!/usr/bin/env python3
"""Provably Unfair - SMD CyberChallenge 2026, solve script by Team Uno."""

from hashlib import sha256
from math import isqrt

from pwn import context, log, remote

HOST = "provablyunfair.challs.smdcyberchallenge.cybersecnatlab.it"
PORT = 21337

# Constants from the challenge source (provably_unfair.py)
RNG_INCREMENT = 7  # x grows by this much at every draw
MODULUS_STEP = 2   # n grows by this much at every draw
SEED_BYTES = 128   # length of the server seed
WHEEL_SIZE = 37    # numbers 0-36

context.log_level = "info"


def recover_state(p1, p2, p3, step=1):
    """Recover the RNG state (x, n) from three server seeds `step` draws apart.

    Returns the state right after p3 was produced, or None if not found.
    S and s describe how far the state moves between two of the seeds:
    x grows by S, n grows by 2 * s.
    """
    S = RNG_INCREMENT * step
    s = step
    bound = 15 * s + 3

    for d1 in range(-3 * s - 2, bound):
        for d2 in range(-3 * s - 2, bound):
            diff = d2 - d1
            if diff == 0:
                continue

            r = 2 * (S**2) - p3 + 2 * p2 - p1 - 4 * s * d2
            if r % diff != 0:
                continue
            N = r // diff
            if N <= 0:
                continue

            A = 2 * s
            B = -2 * S * N
            C = N * (d1 * N + 2 * s * d1 - (S**2) + p2 - p1) - 2 * s * p1
            disc = B * B - 4 * A * C
            if disc < 0:
                continue
            root = isqrt(disc)
            if root * root != disc:
                continue

            for sign in (1, -1):
                num = -B + sign * root
                if num % (2 * A) != 0:
                    continue
                x = num // (2 * A)
                if (
                    0 <= x < N
                    and pow(x, 2, N) == p1
                    and pow(x + S, 2, N + 2 * s) == p2
                    and pow(x + 2 * S, 2, N + 4 * s) == p3
                ):
                    return (x + 2 * S, N + 4 * s)

    return None


def predict_next(state):
    """Advance the RNG state and return (new_state, next drawn number)."""
    x, n = state
    x = (x + RNG_INCREMENT) % n
    n += MODULUS_STEP
    val = pow(x, 2, n)
    seed = val.to_bytes(SEED_BYTES, "big")
    final = sha256(b"" + seed).digest()
    number = (int.from_bytes(final, "big") // WHEEL_SIZE) % WHEEL_SIZE
    return (x, n), number


def choose_bet(state, credits):
    """Return (new_state, guess, bet) for the next round."""
    if state is None:
        # State not recovered yet: bet the minimum.
        return None, 0, 1
    state, guess = predict_next(state)
    return state, guess, credits


def main():
    io = remote(HOST, PORT)
    past_seeds = []
    state = None

    while True:
        line = io.recvline().decode()

        if "Crediti sufficienti" in line:
            log.success(line.strip())
            log.success(io.recvline().decode().strip())
            break

        if "Crediti disponibili:" in line:
            credits = int(line.split(":")[1].strip())
            state, guess, bet = choose_bet(state, credits)

            io.sendlineafter(b"Numero (0-36): ", str(guess).encode())
            io.sendlineafter(b"Crediti da puntare: ", str(bet).encode())
            io.sendlineafter(b"Il tuo seed (hex): ", str("").encode())
            io.recvuntil(b"Verifica pure con il seed del broker: ")
            seed_hex = io.recvline().strip().decode()
            past_seeds.append(int(seed_hex, 16))

            if state is None and len(past_seeds) >= 3:
                state = recover_state(*past_seeds[-3:])
                if state is not None:
                    log.info(f"Stato recuperato")


if __name__ == "__main__":
    main()
