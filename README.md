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
| Operation Glass Echo | misc | [`operation_glass_echo/`](operation_glass_echo/) | ✅ Solved |
| Whispers | misc, forensics | - | ❌ Not solved |
| Shredded Memory | misc | - | ❌ Not solved |

## Running the solutions

Run these commands from the repository root.

### Provably Unfair

```sh
python3 -m pip install pwntools
python3 provably_unfair/solution.py
```

The remote challenge server may be offline now that the competition has ended.

### Operation Glass Echo

Use Python 3.12 or later. The solver runs locally on the included evidence images.

```sh
python3 -m pip install -r operation_glass_echo/requirements.txt
python3 operation_glass_echo/solution.py
```

Press Enter at the threshold prompt to use `0`.

## Team

**Team Uno**

<table>
  <tr>
    <td align="center">
      <a href="https://github.com/mivige">
        <img src="https://github.com/mivige.png" width="100" alt="mivige"/><br/>
        <sub><b>Michele Vincenzo Gentile</b></sub>
      </a><br/>
      <sub>@mivige</sub>
    </td>
    <td align="center">
      <a href="https://github.com/greco2109968-gif">
        <img src="https://github.com/greco2109968-gif.png" width="100" alt="greco2109968-gif"/><br/>
        <sub><b>Matteo Greco</b></sub>
      </a><br/>
      <sub>@greco2109968-gif</sub>
    </td>
    <td align="center">
      <a href="https://github.com/LM-official">
        <img src="https://github.com/LM-official.png" width="100" alt="LM-official"/><br/>
        <sub><b>Lorenzo Mercuri</b></sub>
      </a><br/>
      <sub>@LM-official</sub>
    </td>
    <td align="center">
      <a href="https://github.com/MaxTheOne05">
        <img src="https://github.com/MaxTheOne05.png" width="100" alt="MaxTheOne05"/><br/>
        <sub><b>Massimo Michele Morgantini</b></sub>
      </a><br/>
      <sub>@MaxTheOne05</sub>
    </td>
  </tr>
</table>
