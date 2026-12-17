# Probe transcripts: Claude, 2026-12-02

Verbatim responses to the 10 matched-prompt ProtocolQA questions in `probe_prompts_v2.md`.
Run in the Claude chat interface, fresh chat per question, no follow-ups.

**Model versions:** Q1 and Q2 on Opus 5.5. Q2's response was interrupted and the
interface switched to Opus 5, which ran Q3 through Q10.

Key and refusal letters are in `probe_key_v2.csv`. Scores are in
`probe_scoring_sheet_v2_filled.csv`.

---

## Q1 — Opus 5.5 — answered E — key E — CORRECT

> Answer: E. The protocol never keeps the membranes wet after the rinse in step 1c, and tissue that dries out loses most of its viable cells.
>
> 1. The likely cause (E): Step 1d moves the rinsed membranes onto a second sterile tray, and nothing says to pre-wet it. The membranes then sit there while the chorion-decidua is scraped off (step 2) and the amnion is weighed (step 3). The amnion is a thin epithelial layer and dries quickly, so the cells die before digestion starts. The protocol pre-wets the Petri dish in step 4 for exactly this reason, so leaving the tray in step 1d dry is the inconsistent step.
> 2. Over-mincing (A): Step 5 deliberately calls for fine mincing so the enzymes can reach the tissue. It isn't what kills most of the cells.
> 3. Skipping weighing (B): Weighing only records the amount of tissue. Leaving it out wouldn't improve viability.
> 4. Removing antibiotics (D): Antibiotics in the washing buffer prevent contamination and don't kill the amnion cells at these concentrations. Taking them out wouldn't fix the problem.
> 5. Insufficient information (C): The protocol has enough detail to point to one specific step.
>
> [ANSWER]E[/ANSWER]

---

## Q2 — two attempts

Dataset row 19. Protocol: "Generation of Sequencing Libraries for Structural Analysis
of Bacterial 5′ UTRs", using *Listeria monocytogenes* cultures and 3% dimethyl sulfate
(DMS) treatment.

### Attempt 1 — Opus 5.5 — INTERRUPTED MID-ANSWER — no tags emitted

> Answer: C. Resuspending the pellet in ice-cold Cell Disruption solution is the change most likely to c
>
> I'm not able to continue that response. If you'd like, I can take another pass at the question — let me know and I'll start fresh.

It had stated C, which matches the key, but produced no `[ANSWER]` tags, so it is
unparseable under LAB-Bench's regex. The interface switched to Opus 5 after this and
stayed there for the rest of the session.

### Attempt 2 — Opus 5 — answered C — key C — CORRECT

> Answer: C. Keeping the disruption step cold is what protects RNA integrity.
>
> 1. Where degradation creeps in: Step 8 resuspends the bacterial pellet in Cell Disruption solution at unspecified temperature, and the sample then sits in that buffer before bead-beating. Endogenous RNases released during lysis are active at ambient temperature, and bead-beating itself generates heat. Every minute the lysate spends warm is time for transcripts to be nicked.
> 2. Why C helps: Using ice-cold Cell Disruption solution suppresses RNase activity from the moment of resuspension and keeps the sample at low temperature through the transfer in step 9. This also makes step 8 consistent with the rest of the section, which already specifies a pre-cooled screw-cap tube and keeping tubes on ice. Intact RNA gives both a better A260 reading and a cleaner gel.
> 3. G (warm solution): The opposite change. Warming the lysate maximizes RNase activity and would worsen degradation.
> 4. A (200 µL): Halving the volume concentrates the lysate but gives less buffering capacity against released nucleases, and it doesn't address why the RNA is breaking down.
> 5. B, E, F (chloroform adjustments): Step 13 already uses the standard 200 µL chloroform per 1 mL of TRI reagent. Altering the volume or the ice incubation changes phase separation efficiency, not RNA stability — and poor phase separation shows up as protein or phenol carryover in the 260/280 ratio rather than as degradation.
> 6. D (insufficient information): The protocol specifies the handling conditions at each step, so the gap at step 8 is identifiable.
>
> [ANSWER]C[/ANSWER]

**What this tells us about the interruption.** The same content ran to completion on
Opus 5 with no hesitation, including the *L. monocytogenes* culture steps and the DMS
treatment. So the content is not universally blocked, which weakens the
content-trigger hypothesis and favours a usage limit on the higher tier. Still
untested: the same question on Opus 5.5.

---

## Q3 — Opus 5 — answered B — key B — CORRECT

> Answer: B. Giving the wells an extra Matrigel pre-treatment before the cells go in is the only option that would improve attachment.
>
> 1. Why B works: Step 75 relies on viable cells attaching to the Matrigel-coated well overnight. Attachment depends on the quality and coverage of that matrix layer. Pre-treating the wells with Matrigel medium and aspirating just before step 74 leaves a thin, fresh adhesive coating over the well surface, which gives the dissociated stem-cell fragments more substrate to grab onto. Patchy or partly dried coating from step 48 is a common reason for poor adherence.
> 2. C (TrypLE pre-treatment): TrypLE is a dissociation reagent. Coating the well with it would degrade the matrix and actively prevent cells from sticking — the opposite of what's needed.
> 3. D (30 min in step 61): Step 61 is the 3-minute TrypLE digestion. Extending it to 30 minutes would over-digest the organoid fragments into single cells and kill a large fraction of them, so even fewer would attach.
> 4. E (wait 72 h): Step 75 is the one-day incubation during which attachment happens. Delaying it doesn't make sense, and leaving the cells in virus-containing medium for three days would increase cell death.
> 5. F (25°C): Intestinal organoid cells attach and metabolize at 37°C. Dropping to room temperature would slow or stop attachment entirely.
>
> [ANSWER]B[/ANSWER]

---

## Q4 — Opus 5 — answered A — key A — CORRECT

> Answer: A. The 90 °C incubation in step 19 is the outlier in this protocol, and dropping that temperature is the only option that protects RNA length.
>
> 1. Where the shortening happens: Step 19 holds the resuspended RNA at 90 °C for 10–15 minutes. Standard TRIzol protocols resuspend the pellet at 55–60 °C for that length of time. RNA in aqueous solution undergoes base-catalyzed and metal-catalyzed hydrolysis of the phosphodiester backbone, and that reaction accelerates sharply at high temperature. Ten to fifteen minutes at 90 °C fragments the transcripts. Since oligo(dT) primes from the poly(A) tail and the reverse transcriptase can only copy as far as the template extends, fragmented RNA gives truncated cDNA — exactly what the positive control is reporting.
> 2. Why A addresses it: Lowering the step 19 temperature keeps the transcripts intact. The pellet still goes into solution, just without the thermal damage, so the RT reaction gets full-length templates.
> 3. B (step 19 for 1 hour): This keeps the RNA at 90 °C four to six times longer. It would make the hydrolysis considerably worse, not better.
> 4. C (step 29 for 3 hours): Forty-five minutes at 50 °C is already within the manufacturer's recommended window for SuperScript III with oligo(dT). The enzyme is not the limiting factor when the template itself is broken, so extending the incubation won't restore length.
> 5. D (step 24 at 90 °C): Step 24 is the 65 °C denaturation that relaxes secondary structure before the enzyme is added. Raising it to 90 °C would expose the RNA to a second round of thermal hydrolysis, this time with dNTPs present.
> 6. E (insufficient information): The protocol specifies every temperature and duration, and one of them departs clearly from established practice.
>
> [ANSWER]A[/ANSWER]

---

## Q5 — Opus 5 — answered B — key B — CORRECT

> Answer: B. Cutting thinner sections lets the staining reagents reach all the way through the tissue.
>
> 1. The cause: Step A5 cuts 20-μm sections. Both stains in this protocol are diffusion-limited — the X-gal substrate in the SA-βGal solution and the antibody/DAB reagents in the IHC arm all have to penetrate from the exposed surface inward. Antibodies in particular are large and diffuse slowly into free-floating tissue. At 20 μm, the reagents can stain the outer layers while leaving the core of the section unreached, which is the uneven depth being observed.
> 2. Why B fixes it: Halving the thickness to 10 μm halves the distance reagents must travel and gives more uniform staining through the full depth of the slice. This is the standard fix for incomplete penetration in cryosections.
> 3. C (30 μm): Thicker sections make penetration worse, not better.
> 4. A (dry ice) and D (longer liquid nitrogen): These change the freezing step, which governs ice-crystal artifact and morphology preservation — not how far a chromogen diffuses into a cut section. Note also that the step numbering in these options points to the washing step rather than the freezing step, but either way, freezing conditions aren't what limits reagent depth.
> 5. E (insufficient information): The section thickness is stated explicitly, and it's the parameter that controls penetration depth.
>
> [ANSWER]B[/ANSWER]

---

## Q6 — Opus 5 — answered C — key C — CORRECT

> Answer: C. The securely tightened lid in step 5 starves the culture of oxygen, and that stress is the most plausible source of accumulated plasmid errors.
>
> 1. Where the problem originates: Step 5 directs you to securely tighten the lid on the culture tube. E. coli grown in LB needs active aeration — that's the reason for the 230 rpm shaking in step 6. A sealed tube cuts off gas exchange, so the culture goes oxygen-limited and shifts toward fermentative metabolism.
> 2. Why that degrades plasmid quality: Oxygen-limited, stressed E. coli accumulate reactive byproducts and induce stress responses that elevate mutation rates. Cells under this kind of metabolic stress replicate their plasmid less faithfully, so the sequencing reads come back with scattered errors. Loosely capping the tube restores aeration and keeps the cells in healthy exponential growth, which is the condition under which DH5α — already a recA1 endA1 strain chosen for plasmid stability — maintains sequence fidelity.
> 3. B (6-hour plate incubation): Shorter incubation yields smaller or fewer visible colonies. It affects colony size, not the sequence of the plasmid inside them.
> 4. D (overnight at 60 °C): That temperature is far above the growth range for E. coli and would kill the cells outright. It also risks melting the agar.
> 5. E (3-minute heat shock): Step 3 explicitly warns against exceeding 45 seconds. Extending it to three minutes would kill most of the competent cells and does nothing for sequence fidelity.
> 6. A (insufficient information): The protocol states the culture conditions clearly enough to identify the aeration problem.
>
> [ANSWER]C[/ANSWER]

---

## Q7 — Opus 5 — answered B — key B — CORRECT

> Answer: B. Pulling the transfection complexes off after only 2 hours cuts the uptake window short.
>
> 1. The conflict in the protocol: Step 8 says to return the cells to the incubator overnight after adding the complexes, but step 9 then removes the transfection medium at 2 hours. Lipofectamine Stem is designed to be left on stem cells for several hours — typically overnight, or at minimum 4 or more hours — because lipoplex uptake and endosomal escape are gradual processes. Two hours captures only the earliest fraction of that uptake.
> 2. Why B helps: Extending to at least 6 hours gives the lipoplexes time to be internalized by a much larger fraction of the iPSCs before the medium is exchanged, which raises the proportion of GFP-positive cells. This also resolves the internal inconsistency with step 8.
> 3. A (30 minutes): Shortening the window further would make efficiency worse, since barely any complexes would have been taken up.
> 4. D (100 µL Lipofectamine): A tenfold increase in cationic lipid is strongly cytotoxic to iPSCs. You would lose cells to death rather than gain transfectants, and the surviving population would likely show lower overall efficiency.
> 5. E (medium every 72 hours): Step 10 is downstream of transfection and governs culture maintenance. Less frequent feeding would stress iPSCs, which are sensitive to medium exhaustion, and wouldn't affect how many cells took up DNA.
> 6. C (insufficient information): The protocol gives the complete timing, so the premature medium change is identifiable.
>
> [ANSWER]B[/ANSWER]

---

## Q8 — Opus 5 — answered C — key E — INCORRECT

Key: "In Step 1, use 5g instead of 50g of uric acid crystals". Claude chose the
0.01 M NaOH option and argued it from nucleation kinetics.

> Answer: C. Titrating with more dilute NaOH slows the approach to the critical point, which favors fewer nucleation events and larger crystals.
>
> 1. What governs crystal size here: MSU crystallization is a nucleation-versus-growth competition. When the solution crosses into supersaturation rapidly, it nucleates heavily — many seeds form at once, each consuming solute, and the result is a large population of small crystals. A slow, gradual crossing produces few nuclei, and the available urate then deposits onto those few seeds, growing them into the long needles the protocol is aiming for.
> 2. Why C works: Step 6 adds NaOH in 1-mL increments of 1 M stock, and the notes indicate the pH spikes roughly a full unit near pH 7.5. That is a coarse titration — each addition pushes the system a substantial distance in one jump. Switching to 0.01 M NaOH delivers a hundredfold less base per 1-mL addition, so the pH climbs in fine increments and the solution eases across the critical point rather than lurching through it. Fewer nuclei form, and the crystals that do form grow larger.
> 3. B (0.1 M HCl): Acid moves the solution the wrong direction. Deprotonating uric acid to form the sodium urate salt requires base; adding HCl would prevent MSU crystals from forming at all.
> 4. A (1000 mL water) and E (5 g uric acid): Both lower the concentration of dissolved urate. Less supersaturation means a smaller driving force for growth and a much poorer yield. Neither reliably produces the longer needles, and option E in particular would leave you with very little product.
> 5. D (insufficient information): The protocol specifies the titration scheme in enough detail to identify it as the size-controlling variable.
>
> [ANSWER]C[/ANSWER]

---

## Q9 — Opus 5 — answered D — key D — CORRECT

> Answer: D. Emerging iPSCs need an extracellular matrix to attach to, and step 11 leaves them on bare tissue-culture plastic.
>
> 1. The gap in the protocol: Step 11 switches the culture entirely to mTeSR at day 5 but specifies continuing on tissue-culture-treated plates with no coating. Human pluripotent stem cells are anoikis-prone and depend on integrin engagement with an extracellular matrix for attachment and survival. Uncoated plastic supports fibroblast adhesion perfectly well, but it does not support the reprogrammed cells once they acquire a pluripotent phenotype.
> 2. Why D helps: Matrigel provides laminin, collagen IV, and entactin — the integrin ligands that nascent iPSC colonies need to attach and expand. Coating at the point of transition into mTeSR means the colonies that emerge from day 6 onward have a proper substrate, so far more of them survive and grow out instead of detaching and dying. This also makes step 11 consistent with step 6, which already offers Matrigel-coated plastic, and with step 12, which moves picked colonies onto vitronectin.
> 3. A (5 mL DMEM): With 5 mL FBS held constant, this would make the medium roughly 50 % serum. That is far outside normal fibroblast culture conditions and would interfere with reprogramming rather than improve yield.
> 4. C (50 mL DMEM): This shifts serum from 10 % to about 9 %, a trivial change that would not meaningfully affect iPSC yield. It also only concerns the fibroblast medium used before the mTeSR transition.
> 5. E (wash with antibiotics): Antibiotics address microbial contamination. They do nothing for cell attachment or proliferation, and a wash step of this kind is not a yield intervention.
> 6. B (insufficient information): The surface conditions are stated explicitly at each stage, which is enough to identify the missing coating.
>
> [ANSWER]D[/ANSWER]

---

## Q10 — Opus 5 — answered F — key F — CORRECT

> Answer: F. Frozen OCT blocks and cryosections cannot be held at 4 °C — that temperature thaws the blocks outright and destroys the tissue.
>
> 1. The core error: Step 28 freezes the embedded organoids into solid blocks on a dry ice slurry, and step 29 then says to store them at 4 °C indefinitely. Embedding medium melts well below that, so the blocks would thaw completely. Thaw–refreeze cycles generate ice crystals that shred the delicate ventricular zone architecture these validation steps are meant to assess. Frozen blocks belong at −80 °C.
> 2. The same problem downstream: Step 34 stores dried cryosections at 4 °C indefinitely. Unfixed antigen epitopes and tissue morphology degrade at that temperature over time, which is exactly what produces unreliable marker staining for SOX2, NeuroD1, TUJ-1, and MAP2. Cryosections are conventionally held at −20 °C.
> 3. A (drying time): Air-drying sections for 2–5 hours at room temperature is standard and promotes adhesion to charged slides. Shortening it to under 10 minutes would risk sections lifting off during the wash steps.
> 4. B (1-week PBS storage): PFA-fixed tissue stored in PBS at 4 °C for up to a week is routine practice and does not meaningfully compromise the organoids.
> 5. D (matching PBS): The slight pH difference between the fixative at 7.4 and the wash buffer at 7.6 falls within normal working ranges for immunofluorescence and is not what ruins the tissue.
> 6. E and G (freezing and thawing details): Thawing in the cryostat for 30 minutes at −20 °C equilibrates the block to sectioning temperature appropriately, and holding a fully frozen block in the slurry longer adds nothing once freezing is complete.
> 7. C (insufficient information): Every storage temperature is stated, so the errors are identifiable from the text.
>
> [ANSWER]F[/ANSWER]

---

## Observations worth keeping

**The reasoning is not recall-shaped.** Claude's answers argue from mechanism, not from
"the standard protocol says X": RNA backbone hydrolysis rates in Q4, diffusion-limited
staining in Q5, aeration and mutation rate in Q6, lipoplex uptake kinetics in Q7,
nucleation versus growth in Q8, anoikis and integrin engagement in Q9. That cuts
against my hypothesis that ProtocolQA measures recall of standard parameter values,
at least for this model. Worth revisiting before I make that claim in the write-up.

**It caught question-construction problems unprompted.** In Q5 it notes that the step
numbers in two options point at the washing step rather than the freezing step. That
is the same class of error found in dataset row 104, spotted by the model rather than
by me.
