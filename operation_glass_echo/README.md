# Operation Glass Echo

| Category | Points | Solves |
|----------|--------|--------|
| `misc` | - | - |

## Description

> Sui social stanno circolando numerose immagini dedicate agli atleti e alle competizioni di **Mediterranea 2026**. Alcune documentano realmente l'evento; altre sono contenuti sintetici diffusi per alterare la percezione pubblica, attribuire partecipazioni mai avvenute e costruire una narrazione falsa della manifestazione.
>
> L'intelligence attribuisce la campagna a **Project MirrorWave**, con il supporto della rete EchoSphere Media. Durante l'analisi della sua infrastruttura è stato recuperato un componente dell'intelligenza artificiale impiegata per produrre le immagini false. Il modulo applica a ogni output un watermark proprietario e impercettibile.
>
> Ti vengono forniti il componente di watermarking e quaranta immagini di provenienza incerta. Determina quali fotografie sono autentiche e quali immagini sono state prodotte dalla pipeline di disinformazione.
>
> Ordina i file per nome e costruisci un bit per ogni immagine:
>
> ```
> 0 = fotografia autentica
> 1 = immagine prodotta dalla pipeline di disinformazione
> ```
>
> `evidence_000.png` rappresenta il bit più significativo ed `evidence_039.png` quello meno significativo. Converti la sequenza completa di 40 bit in esattamente dieci cifre esadecimali minuscole, preservando eventuali zeri iniziali:
>
> ```
> SMDCC{0123456789}
> ```
>
> Tutte le quaranta classificazioni devono essere corrette. I metadati dei file non fanno parte dell'indagine.

### English translation

> Numerous images dedicated to the athletes and competitions of **Mediterranea 2026** are circulating on social media. Some genuinely document the event; others are synthetic content spread to alter public perception, attribute participations that never happened and build a false narrative of the event.
>
> Intelligence attributes the campaign to **Project MirrorWave**, with the support of the EchoSphere Media network. During the analysis of its infrastructure, a component of the artificial intelligence used to produce the fake images was recovered. The module applies a proprietary, imperceptible watermark to every output.
>
> You are given the watermarking component and forty images of uncertain origin. Determine which photographs are authentic and which images were produced by the disinformation pipeline.
>
> Sort the files by name and build one bit per image:
>
> ```
> 0 = authentic photograph
> 1 = image produced by the disinformation pipeline
> ```
>
> `evidence_000.png` is the most significant bit and `evidence_039.png` the least significant. Convert the full 40-bit sequence into exactly ten lowercase hexadecimal digits, preserving any leading zeros:
>
> ```
> SMDCC{0123456789}
> ```
>
> All forty classifications must be correct. File metadata is not part of the investigation.

## Attachments

- [`embedder.py`](embedder.py): watermarking component
- [`evidence/`](evidence/): the 40 evidence images
