# Provably Unfair: Solution notes

Solve script: [`solution.py`](solution.py)

## The idea behind it

### "Random" numbers on a computer are not really random

Most programs get random numbers from a **pseudo-random number generator (PRNG)**. A PRNG is a fixed formula: it keeps an internal *state*, and each call updates the state and produces an output from it. Given the same state, it always produces the same sequence. The numbers only look random to someone who doesn't know the state.

PRNGs used for security (cryptographically secure PRNGs, such as Python's `secrets` module) are designed so that seeing their outputs tells you nothing useful about the state. Simple PRNGs make no such promise. The broker's generator is a simple arithmetic recurrence: at each step it adds 7 to a number, grows the modulus by 2, and outputs a square. It was never designed to keep its state secret.

### What "provably fair" proves, and what it doesn't

The game uses a classic **commit-reveal** scheme:

1. The server picks its seed and publishes its hash (the *commitment*).
2. The player sends their own seed.
3. The drawn number comes from the hash of both seeds together.
4. After the draw, the server reveals its seed, so the player can check it matches the commitment.

This proves the server did not change its seed after seeing the bet. It does **not** make the server's seeds unpredictable. Worse, step 4 hands the player a raw output of the server's PRNG after every round.

### We send an empty seed

The draw is computed as `sha256(player_seed + server_seed)`. Our script always sends an empty player seed, so the draw becomes simply `sha256(server_seed)`. Strictly speaking any seed would do, because we choose it and therefore know it. An empty one just keeps the prediction code as simple as possible.

### Putting it together

1. Every round reveals one server seed, which is one output of a weak PRNG.
2. A few consecutive outputs are enough to work out the PRNG's internal state.
3. With the state, we can run the same formula ourselves and compute the next server seed before the server reveals it.
4. With the next server seed and our own (empty) seed, we know the hash, and so the drawn number, before placing the bet.

At that point the game stops being a lottery: every bet is a guaranteed win.

### The lesson

A commit-reveal scheme is only as fair as the seeds behind it. If the server's seeds come from a predictable generator, revealing them gives the attacker exactly the data needed to predict the next ones. Server seeds should come from a cryptographically secure source, for example `secrets.token_bytes(128)`.

## How the script plays

1. **Warm-up.** Until the RNG state is known, the script bets the minimum (1 credit on `0`) and records the server seed revealed after each draw.
2. **State recovery.** Once at least three seeds are available, it tries to recover the RNG state from the last three (`recover_state`). If that fails, it plays another warm-up round and tries again with the newest three seeds.
3. **Prediction.** With the state known, it predicts each next draw (`predict_next`) and bets all its credits on it. Every win multiplies the credits by 37, so 10 credits pass the 10^14 price after 9 wins.

## Running it

```sh
pip install pwntools
python3 solution.py
```

## Known limitation: it can run out of credits during warm-up

During the competition the script worked on the first try. Later, testing the script against a local simulation of the challenge's RNG (random 1024-bit moduli, 20 runs) showed that it is not always that lucky.

- **About half of the three-seed windows fail.** `recover_state` does not find the state for every set of three consecutive seeds. When it fails, the script waits for one more seed and tries again.
- **Warm-up rounds cost credits.** Each warm-up round is a 1-credit bet that almost always loses, and the account starts with only 10 credits. The script needs the state within the first 9 rounds or it is banned before it can bet on a prediction.

Rounds needed before the state was recovered, over 20 simulated runs:

| Rounds needed | Runs | Outcome |
|---------------|------|---------|
| 3-4           | 13   | success |
| 5-9           | 4    | success |
| 10 or more    | 3    | banned (needed 10, 48 and 60 rounds) |

So a single run succeeds roughly **85%** of the time. Once the state is recovered, the predictions were correct in every simulated run.

**Workaround:** if the script gets banned (`Crediti esauriti`), just run it again. Every connection gets a fresh RNG, so each attempt is independent.
