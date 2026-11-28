# TPF Forschungstagebuch

**Die Geschichte unserer Forschung als begleitender Forschungsbericht** — was wir wann gemacht,
gedacht, probiert und herausgefunden haben. Locker erzählt, wissenschaftlich sauber: jede Zahl
belegt, alle zurückgezogenen Aussagen bleiben sichtbar.

> **🔭 Gerenderte Version (live): [ogerl/tpf-forschungstagebuch auf Hugging Face Spaces](https://huggingface.co/spaces/ogerl/tpf-forschungstagebuch)**
> Dieses Repo ist der **Spiegel** (Quelle + generiertes HTML). Die kuratierte Live-Ansicht läuft auf Hugging Face.

## Worum es geht

Wir bauen **„Digitale Intuition"**: Moving Averages als Tiefpassfilter verschiedener Ordnung — wir lesen
nicht den Preis (verrauscht), sondern das dynamische Verhalten des MA-Systems (Zustandsvektor pro
Zeitstempel), trainieren daraus Restweg-/Restdauer-Vorhersagen (m4-v1.0) und lassen autonome Bots mit
Gedächtnis auf der BTC-Historie entscheiden. Der Mensch prüft nur die Ergebnisse.

Das Tagebuch erzählt die ganze Kette — inklusive der Nullen und der zurückgezogenen Aussagen:
- Kapitel 1–5: Der Anfang, Swap-Demut, TPF-Gründung, die ersten Nullen, die Kaskade
- Kapitel 6–9: Der Mensch als Messgerät (D-38), der Phase-D-Durchbruch, ETH-Stresstest, das erste Modell
- Kapitel 10–12: Robo-Trader-Wettbewerb, v5b (Herde + Repair-Artefakt), v5c (LLM schlägt Mechanik 9/9,
  aber Foren homogenisieren → P-3 beendet)
- Kapitel 13–17: Live-Shadow, Agent-Brief-Runde, Explorer, **v6-FREI** (freie Bots mit Tagebuch)

## Artefakte im Umfeld (alle öffentlich)

| Artefakt | Link |
|---|---|
| 🔭 Dieses Tagebuch (gerendert) | [HF-Space](https://huggingface.co/spaces/ogerl/tpf-forschungstagebuch) |
| 🧭 Zustands-Explorer (Lesart-Panel + Live-Shadow) | [HF-Space](https://huggingface.co/spaces/ogerl/tpf-zustands-explorer) |
| 📦 Trainingsdaten v1 (1h/4h/1d + Features + Labels) | [HF-Dataset](https://huggingface.co/datasets/ogerl/tpf-trainingsdaten-v1) |
| 🤖 Erstmodell m4-v1.0 (HGBR, Freeze `af72229d…`) | [HF-Model](https://huggingface.co/ogerl/tpf-erstmodell-v1) |

## Inhalt dieses Repos

```
├── forschungstagebuch.md      # die Quelle (Markdown, kuratiert)
├── index.html                 # generierte, self-contained Ansicht (build → selbe Datei wie im Space)
├── build/build_journal_html.py  # Build (md → HTML, Quelle-SHA im Header)
└── LICENSE                    # CC BY 4.0
```

### Selbst bauen

```bash
python3 build/build_journal_html.py   # schreibt ../hf/space_tagebuch/index.html (Pfad aus dem Projektkontext)
```

## Ehrlichkeit (I-7)

Alles hier ist **deskriptive Forschung an einer Stichprobe** (BTC-Historie). Kein Anlagerat, kein
Handelssignal, keine Gewinnversprechen. Der ehrliche Out-of-Sample-Test läuft — getimed, nicht geguckt —
als **Live-Shadow 2027** (Eval-Termine E1–E4). Zurückgezogene Aussagen stehen im Tagebuch und bleiben dort.

## Lizenz

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — nennen, verlinken, Änderungen kennzeichnen.
