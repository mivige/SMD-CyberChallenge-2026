# Provably Unfair

| Category | Points | Solves |
|----------|--------|--------|
| `crypto` | - | - |

## Description

> Il 19 novembre su un forum di **BlackMarket Exchange** sono comparse credenziali riconducibili al personale della CJTF FLAD-404. Ora il lotto completo è in vetrina: lo vende **SilentBroker Network**, lo stesso gruppo che il 2 dicembre ha usato un account privilegiato compromesso per inviare messaggi fraudolenti.
>
> Sapere quali account sono nel lotto è indispensabile per revocarli prima che vengano usati di nuovo. Il marketplace però non accetta pagamenti esterni: i crediti si guadagnano solo al *Lotto del Broker*, un gioco di estrazioni "provably fair" in cui il server si impegna sul proprio seed prima che il giocatore scelga il suo, e lo rivela a fine estrazione.
>
> Il nostro account sotto copertura ha appena 10 crediti. Il lotto ne costa 10^14.
>
> `nc provablyunfair.challs.smdcyberchallenge.cybersecnatlab.it 21337`

### English translation

> On 19 November, credentials linked to CJTF FLAD-404 personnel appeared on a **BlackMarket Exchange** forum. The full lot is now on sale from **SilentBroker Network**, the same group that on 2 December used a compromised privileged account to send fraudulent messages.
>
> Knowing which accounts are in the lot is essential to revoke them before they are used again. However, the marketplace does not accept external payments: credits can only be earned at the *Lotto del Broker* ("Broker's Lottery"), a "provably fair" draw game where the server commits to its own seed before the player picks theirs, and reveals it at the end of the draw.
>
> Our undercover account has only 10 credits. The lot costs 10^14.

## Attachments

- [`provably_unfair.py`](provably_unfair.py): challenge source code