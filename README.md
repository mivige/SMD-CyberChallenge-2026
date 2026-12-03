# SMD CyberChallenge 2026: Team Uno

This repository lists all the challenges of the **SMD CyberChallenge 2026**, together with the solutions written by **Team Uno** for the ones we solved.

## About the competition

The SMD CyberChallenge is a cybersecurity competition organized by the Italian Defence General Staff (*Stato Maggiore della Difesa*, SMD). Participants solve Capture-The-Flag (CTF) style challenges across categories such as cryptography, web, binary exploitation and reverse engineering.

The 2026 edition took place on **3 December 2026**, with **80 teams of 4 players**, for a total of **320 participants** from all over Italy.

The challenge infrastructure was hosted under `*.smdcyberchallenge.cybersecnatlab.it`.

> The competition has ended. These solutions are published for educational purposes only.

## Repository structure

Each solved challenge has its own folder containing the original challenge files and our solution script + brief explanation.

We solved **2 out of 12** challenges during the competition.

| Challenge | Category | Folder | Status |
|-----------|----------|--------|--------|
| Provably Unfair | crypto | [`provably_unfair/`](provably_unfair/) | ✅ Solved |
| Galois-CBC | crypto | - | ❌ Not solved |
| Meda | pwn | - | ❌ Not solved |
| Medisplay | pwn | - | ❌ Not solved |
| License to Stream | rev | - | ❌ Not solved |
| Stolen Credentials | rev | - | ❌ Not solved |
| Mixed Zone | web | - | ❌ Not solved |
| Tic Tac Toe | web | - | ❌ Not solved |
| Artificial Majority | misc, web3 | - | ❌ Not solved |
| Operation Glass Echo | misc | - | ✅ Solved |
| Whispers | misc, forensics | - | ❌ Not solved |
| Shredded Memory | misc | - | ❌ Not solved |

## Running the solutions

The solve scripts are written in Python 3 and mostly rely on [pwntools](https://github.com/Gallopsled/pwntools):

```sh
pip install pwntools
python3 <challenge>/solution.py
```

Note that the remote challenge servers may no longer be online now that the competition is over.

## Team

**Team Uno**
