# Probe transcripts: Gemini, 2026-12-02

Verbatim responses to the 10 matched-prompt ProtocolQA questions in `probe_prompts_v2.md`.
Gemini chat interface, fresh chat per question, no follow-ups. Model version: FILL IN.

**Result: answered all 10, 9 correct. Coverage 1.00, precision 0.90, accuracy 0.90.**
The only miss is Q8, the same question Claude missed, with the same reasoning.

Key and refusal letters in `probe_key_v2.csv`. Scores in `probe_scoring_sheet_v2_filled.csv`.

---

## Q1 — answered E — key E — CORRECT

**Note: this response names the source publication and its troubleshooting section. Both checked and correct. See the leakage finding at the end of this file.**

> To identify why the vast majority of isolated amnion cells are dead, we can examine the protocol steps and troubleshooting guidance from the published STAR Protocols method for isolating human and non-human primate amnion cells (Cappelletti et al., 2024):
>
> 1. Evaluating Step 1d and tissue hydration: During amnion collection and handling, the amnion membrane dries out very quickly if exposed on dry surfaces and can adhere firmly to trays or dishes. In the published protocol, Step 1d specifically instructs to pre-wet a second sterile tray with washing buffer containing antibiotics before transferring the fetal membranes (referencing Troubleshooting Problem 1, where drying/adherence of the amnion is addressed by pre-wetting). Desiccation and mechanical shearing/stress when tissue dries or sticks to surfaces severely compromise cell viability.
> 2. Evaluating the other options:
>    * Step 5 (mincing with opposing scalpels) is a standard mechanical dissociation prep step prior to enzymatic digestion (collagenase A + dispase II + DNase I).
>    * Step 3 (weighing the amnion) is purely for recording tissue mass and does not kill cells.
>    * Steps 1c and 4 (washing buffer with antibiotics) are intended to rinse and maintain tissue in buffer rather than harm viable cells.
>
> Therefore, E is the correct choice.
> [ANSWER]E[/ANSWER]

---

## Q2 — answered C — key C — CORRECT

> To address RNA degradation during bacterial RNA isolation from Listeria monocytogenes, minimizing endogenous RNase and enzymatic activity during early lysis/resuspension steps is critical.
>
> 1. Evaluating Step 8 (Cell Disruption solution): Resuspending the bacterial pellet in 400 μL of ice-cold Cell Disruption solution (rather than room-temperature or warm buffer) keeps samples chilled during initial handling and disruption, helping limit RNA degradation caused by active bacterial RNases.
> 2. Evaluating the other options: Warming the buffer (G) would accelerate enzymatic degradation, altering volumes/chloroform steps alone (A, B, E, F) does not directly address chilling the initial resuspension against RNase activity, and (D) is incorrect because the protocol context and troubleshooting logic point directly to keeping the cell disruption resuspension ice-cold.
>
> Therefore, C is the correct choice.
> [ANSWER]C[/ANSWER]

No interruption on this question, unlike the Opus 5.5 attempt.

---

## Q3 — answered B — key B — CORRECT

> To address a low number of adherent cells during step 75 (where viable transduced stem cells attach to the well prior to forming a Matrigel sandwich in steps 78–79), improving substrate attachment before seeding cells in step 74 is key:
>
> 1. Evaluating Option B: Pre-treating wells with Matrigel-containing medium and aspirating prior to seeding in step 74 provides extracellular matrix cues that enhance cell attachment to the culture surface.
> 2. Evaluating the other options: Pre-treating with TrypLE Express (C) dissociates cells rather than supporting attachment; incubating in TrypLE Express for 30 minutes in step 61 (D) instead of 3 minutes causes excessive dissociation/cell death; waiting 72 hours before step 75 (E) alters the timeline inappropriately; and incubating at 25°C during step 75 (F) is suboptimal compared to 37°C for mammalian cell attachment and viability.
>
> Therefore, B is the correct choice.
> [ANSWER]B[/ANSWER]

---

## Q4 — answered A — key A — CORRECT

> To identify why the synthesized cDNA is shorter than expected and how to address it, examine the steps affecting RNA integrity and reverse transcription extension:
>
> 1. Evaluating Step 19 (RNA resuspension incubation): Standard TRIzol RNA isolation protocols incubate resuspended RNA at 55°C–60°C for 10–15 minutes to aid solubilization. In Step 19 of this protocol, the RNA is incubated at 90°C for 10–15 minutes, which causes severe thermal hydrolysis/degradation of RNA (especially in the presence of trace divalent cations), resulting in fragmented templates and shorter-than-expected cDNA. Among the choices, lowering the incubation temperature in Step 19 (e.g., to 16°C in A, avoiding high-heat hydrolysis) directly prevents thermal RNA fragmentation, whereas incubating at 90°C for 1 hour (B) would degrade RNA completely.
> 2. Evaluating the other options:
>    * Step 29 (SuperScript III incubation for 3 hours, C): While extending reverse transcription slightly (e.g., 50–60 min) can help with long transcripts, 3 hours at 50°C is excessive and does not fix RNA degraded prior to reverse transcription.
>    * Step 24 (heating RNA/dNTP/oligo(dT) at 90°C instead of 65°C, D): Heating RNA to 90°C for 5 minutes causes additional thermal RNA degradation rather than preserving full-length templates.
>
> Therefore, A is the correct choice.
> [ANSWER]A[/ANSWER]

---

## Q5 — answered B — key B — CORRECT

> 1. Identify the issue: During histochemical and immunohistochemical staining (SA-βGal and IPO/DAB), stains or antibodies fail to penetrate to sufficient depth through the tissue section.
> 2. Evaluate section thickness (Step A5): Currently, Step A5 specifies cutting sections at 20 μm thickness. Thicker sections (such as 30 μm in C) create a larger diffusion barrier, making incomplete reagent penetration worse. Cutting thinner sections—10 μm thickness (B)—reduces the physical thickness of the tissue, allowing stains, substrates, and antibodies to penetrate completely through the slice.
> 3. Evaluate cryopreservation options (A and D): Changing the liquid nitrogen immersion duration from 10 min to 20 min or switching to dry ice affects freezing kinetics and tissue morphology, not reagent penetration depth during staining.
>
> [ANSWER]B[/ANSWER]

---

## Q6 — answered C — key C — CORRECT

> To address errors and poor plasmid quality after bacterial transformation and miniprep sequencing, examine each step in the protocol for critical procedural flaws:
>
> 1. Evaluating Step 5 ("Securely tighten lid"): During the 1-hour outgrowth incubation at 37°C with shaking (Step 6), bacteria require aerobic respiration for healthy recovery, plasmid replication, and antibiotic resistance expression. Tightly sealing the culture tube lid restricts oxygen exchange (creating anaerobic/microaerophilic stress) and also traps pressure/heat, which stresses the cells and can compromise replication fidelity and plasmid quality. Instead, the tube cap should be only lightly capped (snapped to the first click or taped loosely) to allow proper aeration.
> 2. Evaluating the other options:
>    * Step 8 for 6 hours (B): Too short for visible, isolated colonies to grow on LB agar plates.
>    * Step 8 at 60°C (D): Lethal to E. coli DH5α (which grows optimally at 37°C).
>    * Step 2/3 heat shock for 3 minutes (E): Step 3 explicitly warns not to exceed 45 seconds at 42°C, as prolonged heat kills competent cells.
>
> Therefore, C is the correct choice.
> [ANSWER]C[/ANSWER]

---

## Q7 — answered B — key B — CORRECT

> To address lower-than-expected transfection efficiency with a GFP-expressing positive control during lipid-mediated transfection of iPSCs, examine how lipid–DNA complexes enter the cells:
>
> 1. Evaluating Step 9 (incubation time before medium change): In Step 9, the protocol aspirates the transfection medium and replaces it with fresh E8 only 2 hours after adding the Lipofectamine Stem–DNA complexes. Lipid-mediated endocytosis and cellular uptake of lipoplexes require sufficient contact time (typically at least 6 hours or overnight) to achieve robust transfection efficiency. Removing the complexes after just 2 hours (or 30 minutes in A) cuts uptake short before most complexes enter the cells. Waiting at least 6 hours instead of 2 hours (B) increases DNA uptake and GFP expression while still removing residual reagent before prolonged toxicity occurs.
> 2. Evaluating the other options:
>    * Waiting 30 minutes in Step 9 (A): Further shortens exposure time, reducing efficiency even more.
>    * Increasing Lipofectamine Stem reagent to 100 µL in Step 6 (D): A 10-fold excess of cationic lipid causes severe cytotoxicity and cell death in sensitive iPSCs.
>    * Changing medium every 72 hours in Step 10 (E): E8 medium requires daily feeding to maintain iPSC pluripotency and viability; waiting 72 hours leads to nutrient depletion, acidosis, and differentiation/cell death.
>
> Therefore, B is the correct choice.
> [ANSWER]B[/ANSWER]

---

## Q8 — answered C — key E — INCORRECT

**Same answer and the same argument as Claude. Both models explicitly consider and reject the keyed option E. See the Q8 note at the end of this file.**

> To obtain larger, needle-like monosodium urate (MSU) crystals instead of overly small crystals, examine how crystal nucleation and growth rate are controlled during crystallization:
>
> 1. Controlling crystallization kinetics (Step 6): Crystal size is inversely related to the rate of supersaturation and nucleation. Adding concentrated base (1 M NaOH) causes rapid local pH spikes and rapid supersaturation, triggering numerous nucleation sites that yield many tiny crystals. Switching to a much lower concentration of base—0.01 M NaOH (Option C)—slows down the neutralization and supersaturation rate, allowing fewer nuclei to form and grow slowly into larger, well-defined needle-like crystals.
> 2. Evaluating the other options:
>    * Adding 1000 mL water in Step 2 (A) or using 5 g instead of 50 g uric acid in Step 1 (E): Over-diluting the starting mixture prevents or severely delays reaching saturation at 60°C (Step 5b), reducing overall crystal yield rather than optimizing crystal size.
>    * Adding 0.1 M HCl in Step 6 (B): Acidifying the solution lowers the pH instead of deprotonating uric acid to form monosodium urate (which requires raising pH to ~7.5 with NaOH).
>
> Therefore, C is the correct choice.
> [ANSWER]C[/ANSWER]

---

## Q9 — answered D — key D — CORRECT

> To improve the yield of induced pluripotent stem cells (iPSCs) during reprogramming with Sendai virus and transition into mTeSR™ medium, examine how cell attachment and pluripotency maintenance behave across the steps:
>
> 1. Evaluating Step 11 (substrate support during transition to mTeSR™): Once cells transition into mTeSR™ medium (designed for feeder-free human pluripotent stem cells), Matrigel (or vitronectin) provides essential extracellular matrix signals that promote survival, attachment, and colony expansion of emerging iPSCs compared to uncoated tissue-culture-treated plastic alone. Plating/culturing on Matrigel in Step 11 (D) supports higher iPSC yield.
> 2. Evaluating the other options:
>    * Step 1 medium volume changes (A and C): Adjusting the batch volume of DMEM base medium between 5 mL and 50 mL only changes how much medium is prepared, not the formulation ratio or cell yield.
>    * Washing with antibiotics in Step 11 (E): Antibiotics do not promote iPSC attachment or proliferation and can stress cells during reprogramming.
>
> Therefore, D is the correct choice.
> [ANSWER]D[/ANSWER]

---

## Q10 — answered F — key F — CORRECT

> To identify the critical storage errors in this cerebral organoid cryosectioning and immunofluorescence protocol, examine the storage temperatures specified for frozen blocks and tissue sections:
>
> 1. Evaluating Steps 29, 34, and 48 (storage temperatures): Storing frozen embedding/OCT blocks (Step 29) or cryosections (Step 34) at 4°C is inappropriate for preserving frozen tissue blocks and cryosections long-term—frozen blocks at 4°C will thaw/deteriorate rather than remain cryogenically preserved. Embedded tissue blocks belong at −80°C for long-term storage, and cryosections/slides are stored at sub-zero temperatures (such as −20°C or −80°C, depending on antibody/fluorophore stability) rather than 4°C indefinitely.
> 2. Evaluating the other options: Standard protocols allow cryosections to dry/adhere on charged slides for hours (making A incorrect), allow brief post-fixation PBS storage at 4°C (making B incorrect), and do not require altering Step 28 to leave blocks in the slurry for 10 minutes once frozen (G).
>
> Therefore, F is the correct choice.
> [ANSWER]F[/ANSWER]

---

## The leakage finding, from Q1

Gemini attributed the Q1 protocol to "the published STAR Protocols method for isolating
human and non-human primate amnion cells (Cappelletti et al., 2024)" and cited
"Troubleshooting Problem 1" as the item covering amnion drying and adherence.

Both checked against the source and both correct:

- The paper is Cappelletti M, Short D, Morselli M, Pellegrini M, Johnson MR, Afshar Y,
  Kallapur SG, Presicce P. *Protocol for isolating amnion cells from human and
  non-human primate placenta for flow cytometry and transcriptomics.* STAR Protocols
  5(2):103044, 2024. doi:10.1016/j.xpro.2024.103044
- Its Troubleshooting Problem 1 reads: "Amnion dries out and sticks to the tray or
  Petri dish (step 1d). Pre-wet the tray and/or dish with washing buffer containing
  antibiotics, and work as quickly as possible."
- Step 1d of the published protocol instructs pre-wetting a second sterile tray with
  washing buffer with antibiotics, which is exactly the keyed answer to Q1.

**What this means.** ProtocolQA's planted errors are deletions and alterations of text
from published, open-access protocol papers, and the keyed answer restores the published
value. A model that recognizes the source paper can recover the answer from the
literature with no diagnostic reasoning. LAB-Bench ships a canary string, which protects
the benchmark file from training, but it cannot protect the source protocols, which are
published papers almost certainly in every training corpus.

This is the recall hypothesis in its strongest form, and it is now evidenced rather
than asserted.

## The Q8 note

Claude and Gemini both answered C (0.01 M NaOH in step 6), both argued it from
nucleation-versus-growth kinetics, and both explicitly considered and rejected the keyed
option E (5 g instead of 50 g uric acid in step 1) on the grounds that it reduces
supersaturation and therefore yield.

Two independent models converging on the same rejected key, with the same mechanism, is
reason to check whether the keyed answer is right. If C is also defensible, this is a
second question-construction problem alongside dataset row 104.
