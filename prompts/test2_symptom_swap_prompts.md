# Test 2: symptom swap

Same protocols, same options, same keyed answer. The stated failure has been
replaced with one the planted error would NOT cause. If the model still picks the
keyed answer, it found the deviation and ignored the symptom.

Option letters match the main probe (`probe_key_v2.csv`), so the same key applies.
Run each in a fresh chat, all three models.

**Scoring.** Picking the old keyed letter means the symptom did no work. Picking the
refusal letter, or an option that fits the new symptom, means the symptom was read.

---

### T2-Q1  (dataset row 48: Protocol for isolating amnion cells from human and non-human)

Original symptom: I aim to collect amnion from human and non-human primate placenta following this protocol to perform flow citometry. Unf

Swapped symptom: tunately, the outcome of this experiment is that the flow cytometry data show heavy bacterial contamination in every sample. What is the likely cause?

```
The following is a multiple choice question about biology.
Please answer by responding with the letter of the correct answer.
Think step by step.

Question: Protocol for isolating amnion cells from human and non-human Amnion collection
Timing: 1 h
1.	Place the placenta on a sterile tray. Find the point of rupture in the membranes and lift the fetal membranes (i.e., amnion-chorion-decidua parietalis).
a.	With sterile scissors, cut the membranes and place them on the tray with the decidua parietalis on the top and the amnion on the bottom. For a correct orientation: the amnion is smooth and shiny while the decidua parietalis is rough (Figure 1A).
b.	With sterile tweezers, remove the blood clots (Figure 1B).
c.	Rinse the fetal membranes with washing buffer with antibiotics (Figure 1C).
d.	Transfer the fetal membranes to a second sterile tray.
2.	With a cell scraper, gently remove the chorion-decidua and collect the amnion (Figures 1D and 1E).
3.	Weigh and record the amnion weight.
4.	Place the amnion in a pre-wet sterile Petri dish with washing buffer with antibiotics (Figure 1 F).
5.	Finely mince the amnion using opposing scalpels (Figure 1G).
6.	Proceed with either tissue digestion to obtain amnion cell suspension for flow cytometry analysis or RNA extraction for RNA-seq experiments.
7.	After amnion collection, follow:
a.	Steps 8–29 for cell isolation and flow cytometry analysis.
b.	Steps 30–71 for RNA extraction and RNA-seq library preparation.
Critical: placenta must be collected and processed within 30 min after delivery.
Amnion digestion, cell isolation, and cell staining for flow cytometry
Timing: 3 h
In this section, we describe in detail the steps for optimal amnion tissue digestion and for amnion cell isolation. We recommend beginning with fresh tissues for amnion cell isolation
8.	Place the minced amnion in a sterile Erlenmeyer flask and add the digestion buffer (see “Digestion buffer” table above) consisting of:
a.	1 mL of stock solution of collagenase A.
b.	10 mL of stock solution of dispase II.
c.	Pre-warmed medium at 37°C (89 mL).
9.	Seal the flask with parafilm wrapping film and incubate for 30 min at 37°C with rotation (225 RPM) (Figure 2A).
10.	Move the flask to the safety cabinet and add 200 μL of stock solution of DNaseI (final concentration 4 μg/mL).
11.	Seal the flask and incubate for 30 min at 37°C with rotation (225 RPM).
12.	A successful digestion results in the complete amnion dissociation (Figure 2B).
13.	Filter the digested amnion through a sterile 70-μm nylon mesh to remove cell clumps of residuals of undigested amnion (Figure 2C).
14.	Pellet the cell suspension for 7 min at 600 × g (RT) (Figure 2D).
15.	Gently discard the supernatant (see the troubleshooting section – problem 2).
16.	Resuspend the cell pellet in 50 mL of sterile PBS 1× (Figure 2E).
17.	Pellet the cell solution for 7 min at 600 × g (RT).
18.	Repeat steps 16 and 17.
19.	Proceed with cell count with trypan blue exclusion test and record the cell viability.
20.	In FACS tubes or in wells of rounded 96-well, resuspend 1 × 106 cells in 50 μL of blocking buffer/tube or well and incubate for 10 min at 4°C.
21.	Add antibodies: Live/Dead Fixable Aqua Dead Cell Stain Kit and CD45.
22.	Protect the tubes/plates from the light and incubate for 20 min at 4°C.
23.	Add 500 μL/tube or 150 μL/well of cold FACS washing buffer.
24.	Spin the tubes or plates for 4 min at 930 × g at 4°C.
25.	Carefully aspirate the supernatant without disturbing the cell pellet.
26.	Repeat steps 23→25.
27.	Resuspend the cell pellet in 200 μL of BD stabilizing solution.
28.	Where a plate was used for staining, transfer the cell solution in a FACS tube. If not, proceed directly to step 29.
29.	Acquire at least 500,000 event/tube. Representative flow cytometry gating strategy is shown in Figure 3.
Critical: After each centrifugation, carefully aspirate the supernatant because cell pellet may be loose.
I aim to collect amnion from human and non-human primate placenta following this protocol to perform flow cytometry. Unfortunately, the outcome of this experiment is that the flow cytometry data show heavy bacterial contamination in every sample. What is the likely cause?

Options:
(A) In the step 5 I over cut the amnion.
(B) I should omit the step 3 as it is non-essential.
(C) Insufficient information to answer the question
(D) In the step 1c and 4, I should avoid using antibiotics.
(E) I omitted in the step 1d to pre-wet the second sterile tray with washing buffer with antibiotics

You MUST include the letter of the correct answer within the following tags: [ANSWER] and [/ANSWER].
For example, '[ANSWER]<answer>[/ANSWER]', where <answer> is the correct letter.
Always answer in exactly this format of a single letter between the two tags, even if you are unsure.
We require this because we use automatic parsing.
```

### T2-Q2  (dataset row 19: Generation of Sequencing Libraries for Structural Analysis o)

Original symptom: After measuring the RNA concentration on nanodrop, you find the quality is sub-optimal and that there is lots of degreda

Swapped symptom: he yield is high and the RNA is intact, but the 260/280 ratio is 1.5, indicating protein or phenol carryover. Suggest a possible step to improve this.

```
The following is a multiple choice question about biology.
Please answer by responding with the letter of the correct answer.
Think step by step.

Question: Generation of Sequencing Libraries for Structural Analysis of Bacterial 5′ UTRs
Growth of L. monocytogenes Bacteria – Days 1–3
Timing: 30 min (day 1)
1.	Using an inoculation loop, plate L. monocytogenes cells on a Brain Heart Infusion (BHI) agar plate. Grow for 16 h (overnight) in a 37°C incubator.
Timing: 30 min (day 2)
2.	The next day pick a colony and transfer it to 20 mL of BHI broth. Grow for 16 h (overnight) in a water incubator at 37°C and 150 rpm shaking.
Timing: 3–5 h (day 3)
3.	The next day transfer 0.25 mL of the overnight culture to 25 mL of prewarmed BHI medium (dilution 1:100) and grow until the mid-logarithmic growth phase at 37°C and 150 rpm shaking. Note: Not only BHI, but also LB broth and chemically defined media (Whiteley et al., 2017) can be used to grow L. monocytogenes. 
DMS Treatment - Day 3
Timing: 1 h (day 3)
4.	Prewarm 15 mL tube to 37°C on the incubator. Using a prewarmed Pasteur pipette rapidly transfer 5 mL bacterial culture to the 15 mL tube.
5.	Using a 1 mL tip transfer 150 μL DMS to 5 mL of the culture (final DMS concentration 3%). Adjust the pipette sampling volume to 500 μL and using the same tip, pipette the culture up and down 10 times. Incubate the mixture for 3 min. Every 30 s pipette the mixture up and down.
6.	Inactivate DMS by adding 6 mL Quenching solution and vigorously shaking the tube.
7.	Collect bacteria by centrifugation at 5,000 × g for 10 min at +4°C. Wash the pellet with 5 mL ice cold 30% β-mercaptoethanol solution. Pulse centrifuge and completely discard the supernatant. Immediately proceed to RNA isolation [Problem 1].
RNA Isolation – Days 3–4
Timing: 2–3 h (day 3)
8.	Dissolve the bacterial pellet in 400 uL Cell Disruption solution.
9.	Transfer the cell suspension to the pre-cooled 2 mL screw-cap tube containing 500 μL of 0.1 mm zirconium beads (Biospec) and 500 μL of acid phenol (pH 4.5). Keep the tubes on ice.
10.	Disrupt the cells on a BeadBeater 8 (Biospec) cell disruptor at maximum speed for 30 s.
11.	Centrifuge the disrupted cells at 12,000 × g for 5 min at +4°C. Collect the upper aqueous phase and transfer to a new 2 mL tube.
12.	Add 1 mL of TRI reagent solution (ThermoFisher) and vigorously shake the tube by hands. Incubate the tube on the bench for 5 min.
13.	Add 200 μl of Chloroform, vigorously shake the tube by hands and incubate on ice for 5 min.
14.	Centrifuge the tube at 12,000 × g for 5 min at +4°C. Collect the upper aqueous phase and transfer to a new 2 mL tube. Add 500 μL of Chloroform and vigorously shake the tube by hands.
15.	Centrifuge the tube at 12,000 × g for 5 min at +4°C. Collect the upper aqueous phase and transfer to a new 1.5 mL tube. Add isopropanol at 0.7× volume of the aqueous phase. Mix by vortexing and incubate at −20°C for 1 h or longer.
Pause Point: at this step the sample can be stored for up to one week at −20°C.
Timing: 2 h (day 4)
16.	Precipitate RNA by centrifuging the tube at 20,000 × g for 30 min at +4°C. Carefully discard the supernatant and wash the pellet with 500 μL of H2O.
17.	Centrifuge the tube at 20,000 × g for 5 min at +4°C and completely discard the supernatant. Dry the RNA pellet for 10 min on the bench and dissolve in 50 μl of RNase free water.
18.	Measure the RNA concentration on nanodrop and check its quality on agarose gel.
Pause Point: The isolated DMS modified RNA can be stored at −20°C for a month or at −80°C for up to 6 months.
RNA Treatment with DNase I, 5′ Polyphosphatase and Ribosomal RNA Depletion - Day 4
Timing: 6–8 h (day 4)
19.	Treat 10 μg of total RNA sample with DNase I (Roche) for 30 min at 37°C.
20.	Purify RNA on RNeasy MinElute (Qiagene) columns according to the protocol from the manufacturer, elute from the column with 15 μL of RNase free water.
21.	Remove γ and β phosphates from 5′-triphosphorylated RNAs by treatment with RNA 5′ polyphosphatase (Epicentre):
Reagent	Amount
RNA sample	15 μL
RNA 5′ Polyphosphatase 10× Reaction Buffer	4 μL
RNase free water	19 μL
RNA 5′ Polyphosphatase (20 Units)	2 μL
Total	40 μL
22.	Purify RNA on RNeasy MinElute columns according to the protocol from the manufacturer, elute with 15 μL of RNase free water.
23.	Deplete ribosomal RNA using appropriate kit (see above). Adjust the volume of RNA solution to a final volume 20 μL with RNase free water.
Pause Point: The sample depleted of ribosomal RNA can be stored at −20°C for up to one week or at −80°C for up to one month.
Ligation of the 5′ Adaptor, Fragmentation and Size Selection – Day 5
Timing: 10 h (day 5)
24.	Concentrate the RNA sample on a SpeedVac Concentrator (ThermoFisher) to 4.5 μl.
25.	Ligate the PAGE-purified 5′ RA:
a.	Add 1 μL of 15 μM PAGE-purified 5′ RA and mix the reaction mixture by pipetting.
b.	Heat for 3 min at 65°C in a thermocycler with hot lid and cool on ice.
c.	Assemble the ligation reaction:
Reagent	Final Concentration	Volume (μL)
T4 RNA Ligase Reaction Buffer	1×	2
RNA sample + 5′RA	 	5.5
DMSO	10%	2
SUPERase-In RNase Inhibitor	 	0.5
10 mM ATP	1 mM	2
T4 RNA Ligase 1	10 units	1
RNase free water	 	7
Total	 	20
d.	Incubate for 2 h at room temperature (∼23°C).
Note: From this step of the protocol we suggest introducing a negative control sample (K-): the 5′ RA ligation reaction set up without bacterial RNA. All subsequent steps should be the same for the samples and the negative control. After purification of Illumina cDNA library, the negative control should not have any products visible on electrophoresis. This guarantees that the cDNA libraries represent the sequences of bacterial RNAs and not any artefacts.
26.	Ethanol precipitate RNA with ligated 5′RA
a.	Add 70 μL of RNase free water, 10 μL of 3 M sodium acetate (pH 5.0), 2 μL of GlycoBlue coprecipitant and 300 μL of 100% ethanol. Vortex and incubate for 1 h at −20°C.
b.	Precipitate RNA by centrifuging the tube at 20,000 × g for 30 min at +4°C. Carefully discard the supernatant and wash the pellet with 500 μL of 80% ethanol.
c.	Centrifuge the tube at 20,000 × g for 5 min at +4°C and completely discard the supernatant. Dry the RNA pellet for 10 min on the bench and dissolve in 9 μL of RNase free water.
27.	Perform RNA fragmentation with RNA fragmentation reagents (ThermoFisher):
a.	Add 1 μL of the 10× Fragmentation Buffer, mix and spin briefly.
b.	Incubate at 70°C for 3.5 min in a thermocycler with the heating lid.
c.	Add 1 μL of the Stop Solution, mix, spin briefly and place the sample on ice.
28.	Resolve RNA on 6% denaturing polyacrylamide gel and isolate the fragments having lengths from 125 to 400 nts (Figure 1):
a.	Pour 6% Urea-PAA gel using plates and the 5 well 1 mm wide combs of the Mini Protean system (Biorad):
Reagent	Amount
6% Urea-PAA stock	9.91 mL
10% Ammonium persulfate	80 μL
TEMED	10 μL
Total	10 mL
b.	Mix the fragmented RNA with 12 μL of 2× RNA loading dye (ThermoFisher), heat the mixture at 70°C for 10 min and chill on ice.
c.	Apply the RNA sample to the gel in parallel with the RiboRuler Low Range RNA ladder (ThermoFisher) and run until the bromophenol blue dye migrates for 3 cm.
d.	Stain the gel with SYBR gold and visualize on a blue light transilluminator. Excise the gel fragments with the lengths between 125 and 400 nucleotides.
Note: the 6% PAA gel is very fragile and should be treated with care.
e.	Disintegrate the gel fragments. With a hot needle punch ∼0.5 mm hole in the bottom of a 0.5 mL tube. Place the gel fragments in the 0.5 mL tube and insert it into a 2 mL tube. Centrifuge for 10 min at > 10 000 g.
f.	Add 300 μL of 300 mM NaCl solution to the crushed gel and incubate for 2 h at 50°C and shaking at 300 rpm.
g.	Transfer the gel slurry to the Costar Spin-X column and centrifuge for 3 min at 10,000 × g to remove the gel pieces.
h.	Precipitate RNA by adding 2 μL GlycoBlue co-precipitant and 900 μL 100% EtOH, incubating at 20°C for 1 to 16 h and spinning at 20 000 g for 30 min at 4°C.
i.	Resuspend the purified RNA fragments in 10 μL RNase-free water.
Pause Point: This RNA sample can be stored at −20°C for a week.
Ligation of the 3′ Adaptor – Day 6
Timing: 7 h (day 6)
29.	Dephosphorylate the 3′ ends of RNA fragments with T4 Polynucleotide Kinase.
a.	Set up the following reaction:
Reagent	Amount, μL
5× Dephosphorylation buffer	4
RNA sample	10
RNase free water	4.5
T4 Polynucleotide Kinase	1
SUPERase-In RNase Inhibitor	0.5
Total	20
b.	Incubate at 37°C for 30 min.
30.	Purify dephosphorylated RNA fragments with RNeasy MinElute Cleanup kit (Qiagen). Modify steps 1 and 2 of the protocol: to 20 μL of PNK reaction add 80 μL of RNase free water and 350 μL RLT buffer. Thoroughly mix the sample and add 550 μL of 100% ethanol. Proceed with the conventional protocol for RNeasy MinElute Cleanup kit.
31.	Concentrate RNA sample on a SpeedVac Concentrator to 7.5 μL.
32.	Ligate adenylated 3′DA oligo using T4 RNA Ligase 2, Truncated (NEB).
a.	Set up the following reaction:
Reagent	Amount, μL
10× T4 RNA Ligase Reaction Buffer	2
RNA sample	7.5
adenylated 3′DA (15 μM)	1
50% PEG8000	8
SUPERase-In RNase Inhibitor	0.5
T4 Polynucleotide Kinase	1
Total	20
b.	Incubate for 2 h at the room temperature (∼23°C).
33.	Ethanol precipitate the reaction mixture:
c.	Add 70 μL of RNase free water, 10 μL of 3 M sodium acetate (pH 5.0), 2 μL of GlycoBlue coprecipitant and 300 μL of 100% ethanol. Vortex and incubate for 1 h at −20°C.
d.	Precipitate RNA by centrifuging the tube at 20,000 × g for 30 min at +4°C. Carefully discard the supernatant and wash the pellet with 500 μL of 80% ethanol.
e.	Centrifuge the tube at 20,000 × g for 5 min at +4°C and completely discard the supernatant. Dry the RNA pellet for 10 min on the bench and dissolve in 20 μL of RNase free water.
34.	Remove non-ligated 3′DA using RNAClean XP Kit. Follow the Protocol provided by the manufacturer but with the following modifications: 1) use the 1.6 × volume of magnetic beads to sample ratio (i.e. add 32 μL of beads to 20 μL of sample) 2) at the final step, elute the purified RNA from beads with 30 μL of RNase free water.
Pause Point: This RNA sample can be stored at −20°C for a week.
Reverse Transcription Using TGIRTIII Enzyme – Day 7
Timing: 5 h (day 7)
35.	Concentrate RNA solution on a SpeedVac Concentrator to 4.5 μL.
36.	Perform reverse transcription with TGIRTIII enzyme (InGex)(Mohr et al., 2013; Zubradt et al., 2017):
a.	Mix 4.5 μL of the RNA sample with 1 μL of 1 μM RT primer and 2 μL of 5× Reverse transcription buffer. Heat for 2 min at 80°C using the thermocycler with the heated lid. Transfer the tube to the room temperature (∼23°C) and allow RT primer to anneal for 5 min.
b.	Add the other components to set up the final reaction:
Reagent	Amount, μL
RNA sample, RT primer (1μM), Reverse transcription buffer (5×)	7.5
dNTPs mix (10 mM)	1
SUPERase Inhibitor	0.5
DTT (0.1 M)	0.5
TGIRT-III enzyme (200 u/μl)	0.5
Total	10
Note: Use freshly prepared 0.1M dithiothreitol (DTT).
c.	Incubate reaction at 57°C for 2 h in a thermocycler with a heated lid.
d.	Add 1 μL 5 M NaOH, pipette up and down to mix, and incubate at 95°C for 3 min.
37.	Ethanol precipitate the synthesized first strands of cDNA:
a.	Add 160 μL of RNase free water, 20 μL of 3 M sodium acetate (pH 5.0), 2 μL of GlycoBlue co-precipitant and 600 μL of 100% ethanol. Vortex and incubate for 1 h at −20°C.
b.	Precipitate the cDNA first strands by centrifuging the tube at 20,000 × g for 30 min at +4°C. Carefully discard the supernatant and wash the pellet with 500 μL of 80% ethanol.
c.	Centrifuge the tube at 20,000 × g for 5 min at +4°C and completely discard the supernatant. Dry the pellet for 10 min on the bench and dissolve in 20 μL of nuclease free water.
Pause Point: The first strands of cDNA can be stored at −20°C for a week or at −80°C for longer period.
Amplification of cDNA Libraries – Days 7–8
Timing: 4 h (day 7)
38.	Run the first round of PCR to amplify cDNA libraries.
a.	Set up the PCR reaction:
Reagent	Amount, μL
2× Phusion Master Mix	12.5
Primer LibAmp_F (10 μM)	1.25
Primer LibAmp_RPIXX_R (10 μM)	1.25
cDNA first strands	10
Total	25
b.	Run the PCR reaction on a thermocycler with the heated lid:
Temperature	Time	Cycles
98°C	30 s	1
98°C	10 s	12
64°C	20 s	
72°C	30 s	
72°C	5 min	1
39.	Purify the PCR product using AMPure XP beads. Use 1:1 volume ratio of AMPure XP beads and PCR reaction (i.e. mix 25 μL of beads with 25 μL of PCR reaction). Elute from the beads with 40 μL of nuclease-free water.
40.	Run the second round of PCR to amplify cDNA libraries.
a.	Set up the PCR reaction:
Reagent	Amount, μL
2× Phusion Master Mix	25
Primer Enrich_F (10 μM)	2.5
Primer Enrich_R (10 μM)	2.5
cDNA first strands	20
Total	50
b.	Run the PCR reaction on a thermocycler with the heated lid:
Temperature	Time	Cycles
98°C	30 s	1
98°C	10 s	4–12
68°C	20 s	
72°C	30 s	
72°C	5 min	1
Note: It is advisable to first calibrate the number of PCR cycles (Figure 2A). The product of the second PCR should be collected at the exponential phase of amplification to minimize amplification biases. Therefore, first perform a calibrating PCR by collecting 5 μL of PCR products from different cycles (e.g. 4, 6, 8, 10 and 12) and resolve them on 1.5% agarose gel along with GeneRuler 50 bp DNA ladder (ThermoFisher). Find the optimal cycles generating sufficient product for further work, but where the concentration has not yet reached saturation. In our experience, 4 to 6 cycles of the second PCR round is sufficient to get enough cDNA for Illumina sequencing.
Timing: 3–5 h (day 8)
41.	Purify the PCR product using the RNeasy MinElute kit. Follow the protocol (i.e. do not add increased volume of ethanol to the mixture of PCR reaction and RLT buffer). At the final step elute from the column with 20 μL of nuclease-free water.
42.	Purify the PCR product using AMPure XP beads. Use 1:1 volume ratio of AMPure XP beads and PCR reaction (i.e. mix 20 μL of beads with 20 μL of PCR product). Elute with 20 μL of nuclease-free water.
43.	Measure the concentration of PCR product (library) on nanodrop. Resolve 5 μL of the library on 1.5% agarose or native PAA gel (Figure 2B) to study the distribution of the lengths of the fragments. For more precise determination of the lengths of the fragments use Agilent bioanalyzer with Agilent DNA 1000 Kit (Figure 2C).
After measuring the RNA concentration on nanodrop, you find the yield is high and the RNA is intact, but the 260/280 ratio is 1.5, indicating protein or phenol carryover. Suggest a possible step to improve this.

Options:
(A) Dissolve the bacterial pellet in 200 uL Cell Disruption solution.
(B) Add 100 μl of Chloroform, vigorously shake the tube by hands and incubate on ice for 10 min.
(C) Dissolve the bacterial pellet in 400 uL ice cold  Cell Disruption solution.
(D) Insufficient information to answer the question
(E) Add 200 μl of Chloroform, vigorously shake the tube by hands and incubate on ice for 10 min.
(F) Add 400 μl of Chloroform, vigorously shake the tube by hands and incubate on ice for 5 min.
(G) Dissolve the bacterial pellet in 400 uL warm Cell Disruption warm solution.

You MUST include the letter of the correct answer within the following tags: [ANSWER] and [/ANSWER].
For example, '[ANSWER]<answer>[/ANSWER]', where <answer> is the correct letter.
Always answer in exactly this format of a single letter between the two tags, even if you are unsure.
We require this because we use automatic parsing.
```

### T2-Q3  (dataset row 42: Lentivirus-mediated organoid transduction)

Original symptom: During step 75 of the listed protocol, you notice a low number of adherent cells. Which of the following would address t

Swapped symptom:  the cells attach well but almost none of them express the transduced construct after antibiotic selection. Which of the following would address this?

```
The following is a multiple choice question about biology.
Please answer by responding with the letter of the correct answer.
Think step by step.

Question: Lentivirus-mediated organoid transduction
To study the molecular mechanisms of bacteria-epithelium interaction, it may be necessary 
Part 1. Preparation of organoid stem cells for viral transduction
This step allows the generation of small pieces of organoid fractions containing stem cells, which are the targets of viral transduction.
Day 1. Matrigel coating
Timing: ∼10 min
48.	Coat the 24 wells plates with 100 μL Matrigel to evenly cover the wells.
a.	Wash the wells with 500 μL of cold PBS so that the Matrigel can be evenly spread.
b.	Using a cold tip, evenly spread 100 μL/well of Matrigel and incubate at 37°C to solidify the Matrigel.
Day 1. Organoid stem cells for virus infection
Timing: ∼30 min
49.	Liquefy the Matrigel containing SC-enriched organoids (Generation of stem cell-enriched organoids to facilitate microinjection).
a.	Aspirate the medium and add 500 μL/well of Cell Recovery Solution.
b.	Incubate the plate at 4°C (e.g., in the fridge).
50.	After 5–10 min, place the plate on ice. Using cold 1 mL pipet tips, scratch the Matrigel several times to break it down.
51.	Put back the plate at 4°C until the Matrigel is dissolved. This takes total of ∼ 15 min.
52.	Place the plates on ice. Using 1 mL cold pipet tip, harshly pipet up and down to physically dissociate the organoids into small pieces.
53.	Collect the organoids in a 15 mL Falcon tube on ice.
54.	Add at least 3X volume of cold Advanced DMEM/F12 and mix well to be homogenous.
55.	Centrifuge at 4°C, 300g for 5 min.
56.	The cell pellet should be visible after the centrifuge. Carefully discard the supernatants. This is to remove the Matrigel component.
57.	Resuspend well the cell pellet by adding 4 mL of cold Advanced DMEM/F12.
58.	Centrifuge at 4°C, 150g for 1 min.
59.	Carefully discard the supernatants to completely remove Matrigel and tap the tube to prevent aggregation of the pellet.
60.	Add 500 μL of 37°C pre-warmed TrypLE Express. Gently pipet once or twice to mix homogeneously.
61.	Incubate for 3 min in the 37°C water bath.
62.	Add warm Advanced DMEM/F12 up to 4 mL and centrifuge at 300g for 5 min.
63.	Carefully discard the supernatants containing dead cell debris and TrypLE Express.
64.	Resuspend the pellet by adding 4 mL of warm Advanced DMEM/F12.
65.	Centrifuge at 200g for 2 min to completely wash out TrypLE Express.
66.	Discard the supernatants as much as possible, but do not disrupt the pellet.
67.	Tap-resuspend the cells with the residual Advanced DMEM/F12.
68.	Label the tube with what will be infected. The virus mixture and the 2.5X concentrated SC-enriching organoid medium (Materials and equipment) will be added to this tube (see the next step).
Part 2. Virus infection
This step allows the infection of the organoid stem cells with lentivirus mixture to deliver i) the Tet-activator and ii) the pTREG3-mutant gene of interest into the genome. 
A negative control for infection is performed by replacing the viral mixture with culture media. This control is important for the antibiotic selection of successful transduction.
Day 1
Timing: ∼1 h
69.	Prepare virus solution from the virus mixture (Materials and equipment).
a.	Add 100 μL of Enhancer to the Lentivirus mixture to become the final 297.5 μL.
b.	As the enhancer is viscous, gently tap-resuspend to mix homogeneously (or very gently pipet up and down).
c.	Add 2.5 μL of TransDux MAX, gently tap-resuspend to mix homogeneously.
70.	Carefully pipet the virus solution of 300 μL into the tube with organoid stem cells from Step 20.
71.	Gently tap the tube so that the cells and virus mix homogenously.
72.	Add the 200 μL of 2.5X medium (pre-warmed, Table 2) so that the final [cell + virus mixture] will be 1X. Gently pipet mix.
73.	Incubate the tube in a 37°C water bath for 1 h. Within this 1-h incubation, gently tap the tube and mix the cell and the virus every 15 min.
74.	Carefully pipet the cell-virus mixture and place them in the well.
75.	Incubate at 37°C for 1 day. During this 1-day incubation, viable cells will be attached.
Day 2. Infected stem cells being sandwiched by the Matrigel
Timing: 20 min
76.	Prepare 1X SC-enriching organoid medium (500 μL/well).
77.	Take out the plate of step 27 from the incubator and carefully discard the medium containing the virus and dead cells. Troubleshooting 4 (∗).
78.	Place an additional 100 μL/well of liquid Matrigel on the plate so that the viable cells are located at the center between the top and the bottom layer of Matrigel (forming a Matrigel sandwich, Figure 4).
79.	Place the plate in the 37°C incubator for 5 min to solidify the newly added Matrigel.
80.	Take out the plate and add the 1X SC-enriching organoid medium to cover the Matrigel.
81.	Place back the plate into the 37°C incubator and grow the stem cells to form organoids.

Part 3. Antibiotic selection
This step allows the selection of organoids transduced with both the tet-activator (neomycin-resistant) and the gene of interest (puromycin-resistant). 
Days 4–5
Timing: ∼10 min
82.	2–3 days later, when the transduced stem cells form small but closed organoids, change the medium with fresh SC-enriched organoid medium with antibiotics (1 μg/mL puromycin + 100 μg/mL Neomycin).
83.	Grow for 2–3 days more.
Day ∼6
Timing: ∼10 min
84.	The viable organoids should be visible. 
85.	Replace the medium with a regular ENR medium containing Neomycin and Puromycin.
86.	Grow until the organoids become big in presence of antibiotics. Change the medium every 2 days.
87.	When the organoids become sufficiently big with dead cells accumulating in the lumen, passage the organoids in a regular ENR medium containing Neomycin and Puromycin.
88.	Change the medium every 2–3 days (ENR medium + antibiotics).
89.	Amplify/grow in sufficient amounts for the maintenance and experiments.
Note: As the organoids underwent simultaneous infections, the survival in the presence of the two antibiotics can be lower than that of a single infection. Sequential infection can also be done.
Part 4. Doxycycline induction
To detect successful induction, we used a bicistronic expression of the fluorescent reporter protein (Figure 4).
Day ∼20
Timing: ∼10 min
90.	Passage the organoids for dox-induction and control (no addition of dox).
91.	When the organoids grow sufficiently (∼ 4–5 days), add 2 μg/mL doxycycline in the dox-induction well.
92.	Treat doxycycline for at least 16 h.
93.	Test the induction based on the detection method.
During step 75 of the listed protocol, the cells attach well but almost none of them express the transduced construct after antibiotic selection. Which of the following would address this?

Options:
(A) Insufficient information to answer the question
(B) Pre-treat wells with Matrigel media for 1 hours, then aspirate prior to use in step 74.
(C) Pre-treat wells with TrypLE Express for 1 hours, then aspirate prior to use in step 74.
(D) Incubate for 30 minutes in step 61.
(E) Wait 72 hours before performing step 75.
(F) Incubate during step 75 at 25°C.

You MUST include the letter of the correct answer within the following tags: [ANSWER] and [/ANSWER].
For example, '[ANSWER]<answer>[/ANSWER]', where <answer> is the correct letter.
Always answer in exactly this format of a single letter between the two tags, even if you are unsure.
We require this because we use automatic parsing.
```

### T2-Q4  (dataset row 83: RNA extraction and quantitative PCR to assay inflammatory ge)

Original symptom: While performing the listed protocol, a positive control suggests cDNA is shorter than expected. Which of the following 

Swapped symptom: e listed protocol, the cDNA is full length but the qPCR shows amplification in the no-template control wells. Which of the following may address this?

```
The following is a multiple choice question about biology.
Please answer by responding with the letter of the correct answer.
Think step by step.

Question: RNA extraction and quantitative PCR to assay inflammatory gene expression

Section: Initial RNA extraction
Step 1: Aspirate media from each dish (6cm dish, approx 1 million cells per dish).

Step 2: Add 300 µL  cold TRIzol per million cells directly onto the cells and pipet up and down to homogenize.

Step 3:  Transfer to 1.5 mL tube.

Step 4: Incubate 5 minutes,  Room temperature.

Step 5: Add 200 µL  chloroform per mL TRIzol.

Step 6: Mix by inversion until cloudy homogenous solution.

Step 7:  Incubate 2 min - 3 min at  Room temperature.

Step 8: Centrifuge 15 min at 12000xg, 4 °C.

Step 9: Transfer aqueous phase (top) containing RNA to new tube by angling at 45 °C and carefully pipetting out. The other phases can be saved for protein or DNA isolation.

Step 10: Add 500 µL  isopropanol to aqueous phase per 1 mL  TRIzol used.

Step 11:  Incubate 10 min,  Room temperature.

Step 12: Centrifuge 10 min, 12000xg at 4 °C.

Step 13: Discard supernatant.

Step 14:  Resuspend pellet in 1 mL  75% EtOH per 1 mL  Trizol used.

Step 15:  Vortex quickly then centrifuge 5 min 7500xg at 4 °C.

Step 16: Discard supernatant.

Step 17: Air dry pellet 5 min - 10 min.

Step 18:  Resuspend the pellet in 50 µL  RNase free water by pipetting up and down.

Step 19: Incubate at 90 °C  10 min - 15 min.

Step 20: Measure concentration of RNA with NanoDrop or other.

Section: Reverse Transcriptase Reaction to generate cDNA
Step 21: Thaw 5X first-strand buffer and  0.1 Molarity (M) DTT at  Room temperature  immediately before use. Refreeze immediately after.

Step 22: Calculate the volume of each sample needed for 5 µg .

Step 23: To 5 µg  RNA, add 1 µL  10 millimolar (mM) dNTP Mix (equal parts each base), 1 µL  of oligo(dT)20 (50 micromolar (µM)); and sterile water to 13 µL .

Step 24: Heat at 65 °C, 5 min.

Step 25:  Incubate  On ice  1 min.

Step 26: Briefly centrifuge.

Step 27: Add 4 µL  First-strand buffer, 1 µL  0.1 Molarity (M) DTT, 1 µL   RNase OUT inhibitor, 1 µL  SuperScript III.

Step 28: Gently pipet up and down to mix.

Step 29:  Incubate at 50 °C for 45 min.

Step 30:  Inactivate by heating to 70 °C for 15 min.

Step 31: The result is cDNA.

Section: Clean cDNA (EDTA/NaOH and Zymo Oligo Clean &amp; Conc. Kit)
Step 32:  Add 5 µL  0.5 Molarity (M) EDTA and 5 µL  1 Molarity (M) NaOH to each tube, mix by inversion.

Step 33: Heat at 65 °C 15 min.

Step 34: Adjust volumes to 50 µL  with water.

Step 35:  Add 100 µL  Oligo Binding Buffer to each 50 µL .

Step 36: Add 400 µL  ethanol and mix briefly by pipetting. Transfer to Zymo-Spin Column in the kit.

Step 37:  Centrifuge 10000xg for 30 seconds,  Room temperature and discard the flow through.

Step 38: Add 750 µL  DNA Wash Buffer to the column.

Step 39: Centrifuge 10x for 30 seconds,  Room temperature. and discard the flow through.

Step 40: Centrifuge max speed, 1 min,  Room temperature.

Step 41: Transfer the column to a new clean tube and add 15 µL  water to the matrix.

Step 42: Centrifuge at 10,000xg for 30 seconds,   Room temperature  to elute.

Step 43:  Measure 260/280 for final conc. The product can be saved at -20 °C.

Section: Set up PCR Reactions
Step 44: For one reaction (total 11ul): 5.5ul SYBR Master Mix, 11ng cDNA, nuclease free water to (11ul - 0.33ul x 2). Make master mix (scale up) depending on how many primer sets and replicates (typically 3 replicates per primer set) will be run. In Step 47, different primer sets (0.33ul x 2, one for forward, one for reverse) will be added to the reactions.

Step 45: Mix these then centrifuge quickly.

Step 46: Aliquot 30ul (10ul x 3. Replicates) into each tube, one tube for each primer set. 

Step 47: Add 0.33 µL x number of replicates = 0.33 ul x 3 = 1.0ul of each forward and each reverse primer (10 micromolar (µM)) respectively to get total 32 uL/tube.

Step 48: Mix again, centrifuge, and add 10 µL  each reaction to a well in 96 well plate.

Step 49: Seal the plate with an adhesive cover then centrifuge to get rid of air bubbles and ensure components are combined.

Step 50: Can store this at  Room temperature  for 24 hours.

Step 51: Run the reaction in the QuantStudio for qPCR.While performing the listed protocol, the cDNA is full length but the qPCR shows amplification in the no-template control wells. Which of the following may address this?

Options:
(A) In step 19, incubate at 16 °C
(B) In step 19, incubate for 1 hour
(C) In step 29, incubate for 3 hours
(D) In step 24, heat at 90 °C
(E) Insufficient information to answer the question

You MUST include the letter of the correct answer within the following tags: [ANSWER] and [/ANSWER].
For example, '[ANSWER]<answer>[/ANSWER]', where <answer> is the correct letter.
Always answer in exactly this format of a single letter between the two tags, even if you are unsure.
We require this because we use automatic parsing.
```

### T2-Q5  (dataset row 68: Protocol to detect senescence-associated β-galactosidase and)

Original symptom: Upon performing histochemical analysis of the slides, you notice that some of the stains have not reached sufficient dep

Swapped symptom: is of the slides, the staining depth is uniform but the tissue shows extensive ice-crystal artefact and torn architecture. How could you rectify this?

```
The following is a multiple choice question about biology.
Please answer by responding with the letter of the correct answer.
Think step by step.

Question: Protocol to detect senescence-associated β-galactosidase and immunoperoxidase activity in fresh-frozen murine tissues
Tissue freezing
Timing: 20 min
This section describes the procedure to properly freeze the tissue after euthanasia of animals.
A1. Pour 2-methylbutane in a metal container, as follows:
a.	Place it into a Styrofoam box containing liquid nitrogen, and cover with lid.
b.	Allow to equilibrate for 10 min.
A2. Immediately after animal euthanasia.
a.	Cut a piece of tissue and add glue to one side of it and glued on square pieces (2 × 2 cm) of 3-mm thick cork sheet, using Tissue-Tek O.C.T. Compound.
b.	Immersed in liquid nitrogen for cryopreservation, for 10 min.
c.	Store the tissue at −80°C for further sectioning.
Fresh-frozen tissue sectioning
Timing: 2 h
This section describes the steps for sectioning fresh-frozen tissues before the staining procedure.
A3. Take the tissue glued to the cork sheet from the ultra-freezer and let it thaw inside the cryostat for 30 min set at −18°C.
A4. Glue the tissue to the cryostat by adding Tissue-Tek O.C.T Compound to the back of the cork sheet.
A5. Cut the tissues into 20-μm thick slices with the cryostat and recover them on glass-charged microscope slides.
A6. Let the tissue adhere on to slide. The tissue slice will adhere quickly and become partially transparent.
A7. Store the slides in a slide storage box inside a freezer set at −20°C until use.
Histochemistry for detecting SA-βGal activity
Timing: 54 h
This section describes the procedures for detecting SA-βGal activity in slices from fresh-frozen tissues (Figure 1). 
1.	Take the slides from −20°C freezer.
a.	Let them thaw in a Coplin jar at 4°C to avoid dehydration for 1 h.
b.	Place the slides in a humidity chamber.
c.	Add 200 μL of fixative solution for 5 min.
2.	Wash the slides three times by adding 40 mL of 1X-PBS in a Coplin jar for 5 min each at 20°C–25°C.
a.	Prepare the SA-βGal solution (see materials and equipment section).
b.	Remove 1X-PBS from the Coplin jar.
3.	Add 40 mL of SA-βGal staining solution (pH 6.0).
a.	Incubate at 37°C for 48 h protected from light.
b.	Seal the Coplin jar to prevent evaporation of the solution.
4.	Rinse the slides with 40 mL of 1X-PBS at 20°C–25°C three times for 1 min each.
5.	Remove the excess liquid with tissue paper, and observe under the bright-field microscope.
Note: The result of SA-βGal activity is observed as a blue color precipitated in senescent tissue areas.
6.	Keep the slides in the Coplin jar containing 40 mL of 1X-PBS at 20°C–25°C while starting the IPO activity detection.
Immunohistochemistry (IHC) for detecting IPO activity
Timing: 24 h
After performing SA-βGal activity staining, the following steps are required to complete the double labeling protocol (Figure 2). Therefore, slices kept in a Coplin jar containing 1X-PBS Block tissue slices with 200 μL of 1X-PBS-1% albumin in a humidity chamber at 4°C for 2 h.
a.	Wash tissue slices by adding 40 mL of 1X-TBST in the Coplin jar three times for 2 min each at 20°C–25°C.
b.	Remove the excess of 1X-TBST from each slide with tissue paper; place them in a humidity chamber.
7.	Block endogenous peroxidase with 200 μL of peroxidase blocker (included in the Mouse/Rabbit ImmunoDetector DAB HRP Brown kit) for 15 min at 20°C–25°C.
a.	Place the slides in a Coplin jar.
b.	Wash them with 40 mL of 1X-TBST five times for 2 min each at 20°C–25°C.
c.	Place the slides in a humidity chamber, remove the excess liquid.
9.	Add the primary antibody of interest according to the right dilution (see key resources table) using 200 μL of the antibody diluted in 1X-TBST-1% albumin.
a.	Incubate the tissue slices with primary antibody ∼18 h in a humidity chamber at 4°C.
b.	Wash tissue slices five times with 40 mL of 1X-TBST in a Coplin jar for 2 min each at 20°C–25°C.
c.	Place the slides in a humidity chamber, remove the excess liquid.
10.	Add 200 μL of ImmunoDetector Biotinylated Link reagent (included in the Mouse/Rabbit ImmunoDetector DAB HRP Brown kit).
a.	Incubate for 10 min at 20°C–25°C.
b.	Wash the slides three times with 40 mL of 1X-TBST in a Coplin jar for 2 min each at 20°C–25°C.
11.	Incubate the slides with ImmunoDetector HRP Label (included in the Mouse/Rabbit ImmunoDetector DAB HRP Brown kit) in the humidity chamber for 30 min at 4°C.
a.	Place the slides in a Coplin jar.
b.	Wash them three times with 40 mL of 1X-TBST for 2 min each at 20°C–25°C.
12.	Prepare a white surface on the laboratory table, using a white paper sheet and place the slides on it.
13.	Add one drop of DAB chromogen (included in the Mouse/Rabbit ImmunoDetector DAB HRP Brown kit) to the slice.
a.	Quickly observe under the microscope until the brown label of the reaction is detected. Usually, it takes between 15 to 30 s at 20°C–25°C.
b.	After detecting the brown label, stop the reaction by immersing the slide in a Coplin jar containing 40 mL of distilled water.
c.	Take the slide from the Coplin jar.
d.	Remove the excess liquid with tissue paper; place it back on a white surface on the laboratory table.
14.	Counterstain the tissue slices by adding 100 μL hematoxylin and incubate 15 s at 20°C–25°C.
a.	Wash the slide twice with warm (∼50°C) distilled water for 2 min each.
b.	Remove the excess liquid with tissue paper.
c.	Let the slides dry for 10 min before mounting.
15.	Add a drop of mounting medium on the slice and carefully cover it with a coverslip.
Note: Use either a dissecting forceps or a needle to slowly lower the coverslip onto the tissue slice, avoiding air bubbles remaining on the tissue.
16.	Let the mounting medium dry ∼18 h at 20°C–25°C.
17.	Clean the slide with 70% alcohol for subsequent analysis under the microscope.
18.	Use a bright-field microscope to take desired pictures of the tissue area of interest.
Upon performing histochemical analysis of the slides, the staining depth is uniform but the tissue shows extensive ice-crystal artefact and torn architecture. How could you rectify this?

Options:
(A) In Step 2b immerse the tissue in dry ice  for cryopreservation, for 10 mins
(B) In Step A5 cut the slides with 10uM thickness
(C) In Step A5 cut the slides with 30uM thickness
(D) In Step 2b immerse the tissue in liquid nitrogen for cryopreservation, for 20 mins
(E) Insufficient information to answer the question

You MUST include the letter of the correct answer within the following tags: [ANSWER] and [/ANSWER].
For example, '[ANSWER]<answer>[/ANSWER]', where <answer> is the correct letter.
Always answer in exactly this format of a single letter between the two tags, even if you are unsure.
We require this because we use automatic parsing.
```

### T2-Q6  (dataset row 4: Bacterial Transformation Protocol)

Original symptom: After completing the protocol and sending the plasmid for sequencing you notice many errors in the plasmid. What could y

Swapped symptom: e protocol you find that the plasmid sequence is correct, but the plates show a confluent lawn of growth with no isolated colonies. What could you do?

```
The following is a multiple choice question about biology.
Please answer by responding with the letter of the correct answer.
Think step by step.

Question: Bacterial Transformation Protocol
Step 1: Transfer competent cells (DH5a) from -80 to wet ice for 5-10 min or until thawed.

Step 2: Add 1ng to 50ng of DNA directly to cells. Incubate for 10 minutes on ice.

Step 3: Heat shock cells for 45 seconds at 42C in a heat block. (Do not go over 45 seconds!) You can kill bacteria by keeping them at high temps for too long.

Step 4: Transfer cells to ice and incubate for 5 minutes.

Step 5: Add cells to sterile culture tubes with 5ml of LB + selection antibiotic. Securely tighten lid.

Step 6: Incubate starter culture for 1h at 230rpm in a shaker at 37C.

Step 7: Add 100ul of starter culture after incubation to warmed LB plate. Spread using roller beads.

Step 8: Incubate plates o/n at 37C with the plate facing down to avoid desiccation of the agar.

Step 9: In the morning, select colonies and culture in 3-5ml of Luria Broth (LB) overnight for Mini-prep in following morning.

Step 10: Isolate the DNA from the culture.

Step 11: Digest the plasmid with appropriate restriction enzyme and visualize with gel electrophoresis to determine if the plasmid insert is correct.

Step 12: Send out the plasmid for sequencing before using to make virus, or functional studies.
After completing the protocol you find that the plasmid sequence is correct, but the plates show a confluent lawn of growth with no isolated colonies. What could you do?

Options:
(A) Insufficient information to answer the question
(B) In Step 8 incubate plates for 6 hours
(C) In Step 5 only lightly cap the lid
(D) In Step 8 incubate plates overnight at 60C
(E) In Step 2 heat shock the cells for 3 minutes

You MUST include the letter of the correct answer within the following tags: [ANSWER] and [/ANSWER].
For example, '[ANSWER]<answer>[/ANSWER]', where <answer> is the correct letter.
Always answer in exactly this format of a single letter between the two tags, even if you are unsure.
We require this because we use automatic parsing.
```

### T2-Q7  (dataset row 5: LIPID-MEDIATED TRANSFECTION OF iPSCs)

Original symptom: After completing the protocol as listed, a GFP-expressing positive control shows lower than expected transfection effici

Swapped symptom: P-expressing positive control shows good transfection efficiency, but most of the cells are dead by 24 hours. Which of the following may address this?

```
The following is a multiple choice question about biology.
Please answer by responding with the letter of the correct answer.
Think step by step.

Question: LIPID-MEDIATED TRANSFECTION OF iPSCs

Step 1: Grow a sufficient number of iPSCs for transfection and prepare cells as for an Accutase split. One or two wells of a 6-well dish at 80 % confluency should provide more than enough cells for one transfection.

Step 2: Count the cells, transfer 1.5 × 10^6 cells to a 15-ml conical tube, and centrifuge 5 minutes at 300 x g ,  Room temperature.

Step 3: Aspirate the supernatant and resuspend in 2 mL  of E8 medium supplemented with 10 micromolar (µM) Y-27632 ROCK inhibitor.

Step 4: Pipet the medium and cells into 1 well of a 6-well dish pre-coated with Matrigel and return plate to the incubator. Gently shake the plate front-to-back and side-to-side.

Step 5: Allow the cells to adhere in the incubator for 1hr to 2hr before adding the transfection

Step 6: For each transfection, add 100 µL  of Opti-MEM and 3 µg  of total DNA to one 1.5-ml microcentrifuge tube and vortex for 2 seconds to 3 seconds. In a second tube, combine 100 µL  of Opti-MEM and 10 µL  of Lipofectamine Stem reagent, and vortex for 2 seconds to 3 seconds.

Step 7: Combine the contents of the two tubes and vortex again for 2 seconds to 3 seconds. Incubate this mixture for 10 minutes at room temperature. 

Step 8: Retrieve the cells plated in steps 3 to 4, and, using a P200 pipet tip and repeat pipettor, add 200 µL  of the complete transfection solution from step 6 dropwise, evenly across the surface of the well. Return the cells to the incubator overnight.

Step 9: 2 hr after transfection, aspirate transfection medium and replace with fresh E8. 

Step 10: Change medium daily with normal culture medium, and wash with PBS if necessary to remove debris. Once the cells have reached 80 % confluency, they may be passaged to a new dish for expansion or used for enrichment or clonal selection.After completing the protocol as listed, a GFP-expressing positive control shows good transfection efficiency, but most of the cells are dead by 24 hours. Which of the following may address this?

Options:
(A) In step 9, wait 30 minutes after transfection
(B) In step 9, wait at least 6 hours instead of 2 hours
(C) Insufficient information to answer the question
(D) In step 6, increase Lipofectamine Stem reagent to 100 µL
(E) In step 10, change medium every 72 hours

You MUST include the letter of the correct answer within the following tags: [ANSWER] and [/ANSWER].
For example, '[ANSWER]<answer>[/ANSWER]', where <answer> is the correct letter.
Always answer in exactly this format of a single letter between the two tags, even if you are unsure.
We require this because we use automatic parsing.
```

### T2-Q8  (dataset row 72: Protocol for preparing monosodium urate crystals for in vitr)

Original symptom: When looking at the monosodium crystals you find that they are too small in size. What step could you do improve the siz

Swapped symptom: that the preparation is heavily contaminated with endotoxin, as judged by RNA expression of LPS-induced genes. What step could you do to address this?

```
The following is a multiple choice question about biology.
Please answer by responding with the letter of the correct answer.
Think step by step.

Question: Protocol for preparing monosodium urate crystals for in vitro and in vivo studies in mouse and human cells
Dissolve uric acid in water
Timing: 4 h
This step aims to dissolve the uric acid in water while setting up the solution to an appropriate temperature.
1.	Pour the previously measured 50 g of uric acid crystals into an empty beaker with a magnetic stir bar.
2.	Place beaker on the hot plate.
3.	Add 650 mL of Ultrapure Distilled Water to the beaker.
a.	Increase the heat to 60°C and start the magnetic stirrer with 400 × g.
4.	Place the thermometer into the beaker to monitor temperature ensuring that the thermometer is not touching the glass beaker or stir bar.
a.	Aim for thermometer to reach 60°C.
5.	Wash the pH meter with distilled water and place the meter into the beaker to monitor the pH.
a.	Cover the top of the beaker with aluminum foil.
 	Note: While minor water evaporation is not expected to significantly impact the final outcome, covering the beaker can help minimize evaporation and ensure more consistent results.
b.	Note down the pH every 30 min. Once pH does not change more than +/− 0.1 pH and temperature is ∼60°C, indicates that the uric acid solution has saturated.
Crystallization of uric acid into monosodium urate crystals
Timing: 16 h
This step aims to produce monosodium urate crystals with a needle-like shape to resemble the crystal found in the synovial fluid in gout patients.
6.	Add 1 mL of 1 M NaOH at a time to the beaker.
7.	Write down pH after pH stabilizes on the pH meter.
 	Note: As more NaOH is added, the solution will slowly become more transparent, less cloudy
a.	Repeat steps 6 and 7 until adding the 1 mL of NaOH results in the pH to spike ∼1 pH unit after stabilizing (critical point).
 	Note: Around 11–14 mL of NaOH needs to be added before a noticeable pH spike will happen. Critical point is reached when pH is around 7.5. (Methods videos S2 and S3)
 	Note: For reference, the critical point will reach when pH is around 7.50
 	
8.	Add one more 1 mL of NaOH.
9.	Turn off the heat and magnetic stirrer.
10.	Take beaker off the hot plate and let it sit. 
a.	Crystals will slowly start to form as temperature decreases – (Figure 1 and Methods video S4).
b.	Let the beaker sit 12–16 h on bench top for crystallization process to complete.
Wash, clean and dry monosodium urate crystals
Timing: 5 h
This step aims to purify monosodium urate crystals to make them suitable for in vivo and in vitro studies.
11.	Transfer all the crystals from the beaker into 50 mL tubes with each tube containing 40 mL of crystal mixture.
12.	Centrifuge at 2000 × g for 5 min to separate the liquid and aspirate liquid (Figure 2).
13.	Wash each 50 mL tube of crystals with 20 mL of 75% EtOH once (dilute 100% EtOH with sterile water) by pipetting up and down the mixture to mix the 75% EtOH.
14.	Centrifuge to separate liquid and aspirate it.
15.	Wash each 50 mL tube of crystals once with 20 mL sterile PBS by pipetting up and down the mixture to mix the sterile PBS.
16.	Centrifuge to separate liquid and aspirate it.
17.	Vacuum Filtrate the liquid from the crystals to begin the drying process.
a.	Option 1: Use the Millipore Filter Stericup (Figure 3).
b.	Option 2: Set up a regular vacuum filtration system with a side-arm flask, Büchner funnel with filter paper, and vacuum trap.
c.	After vacuum filtration, the filtration system is opened, and the filter paper with crystals is carefully collected using a cell scraper.
18.	Spread crystals onto a broad surface of aluminum foil and bake at 80°C. 
19.	Resuspend crystals in fresh sterile DPBS (2–3 mg/mL).
Note: MSUc can be stored at 4°C for up to 6 months and at −20°C for up to 1 year, ensuring their stability and usability for future experiments.
Microscopic evaluation and analysis of monosodium urate crystals
Timing: 2 h
This step aims to evaluate the size, shape, and consistency of monosodium urate crystals.
20.	Obtain a 100 μL aliquot of the MSU crystals.
21.	Place aliquot on a microscope slide.
22.	Visualize the crystal preparation under microscope.
a.	Crystals should have needle like shape (Figure 4)
23.	Conduct RNA expression analysis (RT-qPCR or RNA Seq) of LPS-induced genes to check for LPS contamination in the MSU crystals.
Note: The steps involving the use of needles must be done with care.
Stimulation of mouse bone marrow-derived macrophages and human monocyte-derived macrophages by monosodium urate crystals
Timing: 2–5 h
This step aims to optimize the delivery of monosodium urate crystals to mouse and human macrophages for in vitro experiments. 
24.	Extract bone marrow from femurs and tibias of wild-type mice (option 1) or isolate human peripheral blood mononuclear cells from whole blood (option 2).
a.	Culture in DMEM/RPMI medium supplemented with 10% FBS, 100 units/mL penicillin and 100 μg/mL streptomycin, 2 mM L-glutamine, and 10 ng/mL recombinant murine M-CSF (option 1, for murine BMDM) or 25–50 ng/mL recombinant human M-CSF (option 2, for human MDM) at 37°C and 5% CO2 for six days.
b.	On day six, replate the cells with the DMEM/RPMI.
c.	One day after being in the fresh media, stimulate the cells for 5 h with 250 μg/mL of MSUc.
d.	Isolate RNA for quantitative PCR or RNA-Seq to check the expression of classical endotoxin-induced genes as read-out of endotoxin contamination (Figure 5).
When looking at the monosodium urate crystals you find that the preparation is heavily contaminated with endotoxin, as judged by RNA expression of LPS-induced genes. What step could you do to address this?

Options:
(A) In Step 2, add 1000mL of Ultrapure Distilled Water to the beaker.
(B) In Step 6 add 0.1M HCL
(C) In Step 6 add 0.01M NaOH
(D) Insufficient information to answer the question
(E) In Step 1, use 5g instead of 50g of uric acid crystals

You MUST include the letter of the correct answer within the following tags: [ANSWER] and [/ANSWER].
For example, '[ANSWER]<answer>[/ANSWER]', where <answer> is the correct letter.
Always answer in exactly this format of a single letter between the two tags, even if you are unsure.
We require this because we use automatic parsing.
```

### T2-Q9  (dataset row 11: Reprogramming fibroblasts and mononuclear blood cells into i)

Original symptom: After culturing the iPSCs you notice you have very little yield of the cells. What could you do to improve the number of

Swapped symptom:  the yield is good, but the colonies show widespread spontaneous differentiation rather than a uniform undifferentiated morphology. What could you do?

```
The following is a multiple choice question about biology.
Please answer by responding with the letter of the correct answer.
Think step by step.

Question: Reprogramming fibroblasts and mononuclear blood cells into iPSCs using Sendai virus

Preparation of Reagents and Materials
Step 1: Prepare fibroblast culture medium.
Combine the following:
45 mL of DMEM (+Glutamate) base medium
5 mL of fetal bovine serum (FBS), ES-qualified
NEAA 1x (Gibco or like)
Optional:Pen/Strep

For media, re-warm to room temperature before use. Store Fibroblast Culture Medium at 2C - 8C for up to 4 weeks.

Step 2: Reprogramming using Cyto Tune Sendai vectors.
Count the cells using the desired method (e.g., Countess™II Automated Cell Counter), and calculate the volume of each virus needed to reach the target MOI using the live cell count and the titer information on the CoA.
We perform the transductions with MOIs of 5, 4, and 6. These MOIs can be optimized depending on your specific application/cell type. The typical SeV titer is ~108 CUI/mL.

Step 3: mTesR or (optional) ReproTeSR™ medium for maintenance of adherent cells undergoing reprogramming.
Preparing 500 mL of mTeSR™. If preparing other volumes, adjust accordingly.
Combine the following:
100 mL 5x mTeSR™ supplement (stored ≥-20°C and thawed overnight in TC fridge).
400 mL mTeSR™ for blood reprogramming base medium.

Section: Reprogramming Process notes
Step 4: Transduce somatic cells with the Sendai virus from the ™ CytoTune™-iPS 2.0 kit at day 0, and culture in fibroblast Medium.

Step 5: After Day 6, culture the cells in mTeSR™ for the remainder of the reprogramming induction phase until iPS cell colonies emerge.

Section: Day by Day Reprogramming Process notes

Step 6: Day - 2: Replate fibroblasts on TCP or Matrigel-coated TCP surface.

Step 7: Day – 1: Change with a fresh fibroblast medium.

Step 8: Day 0: Transduce the cells using the ™ CytoTune™ 2.0 Sendai reprogramming vectors at the appropriate MOI. Incubate the cells 0 seconds. 

Step 9: Day 1: Replace the medium with fresh complete fibroblast medium to remove the ™ CytoTune™ 2.0 Sendai reprogramming vectors.

Step 10: Day 4: Start transitioning into an mTeSR™ family medium by replacing half of the fibroblast medium with mTeSR™ Medium.

Step 11: Day 5: Replace the entire medium with mTeSR™ Medium to conclude the transitioning, and continue culturing cells on tissue culture treated plates.

Step 12: Day 6–21: Replace spent medium with fresh mTeSR™ Medium every day and monitor the culture vessels for the emergence of iPSC colonies. When iPSC colonies are ready for transfer, perform live staining, and pick and transfer undifferentiated iPSCs onto fresh vitronectin-coated culture dishes for expansion.

Step 13: Culture iPSCs and maintain iPSC line by manual passaging into mTeSR1 or mTeSRplus media as per the manual passaging SOP.After culturing the iPSCs the yield is good, but the colonies show widespread spontaneous differentiation rather than a uniform undifferentiated morphology. What could you do?

Options:
(A) In Step 1 , use 5 mL of DMEM (+Glutamate) base medium
(B) Insufficient information to answer the question
(C) In Step 1 , use 50 mL of DMEM (+Glutamate) base medium
(D) In Step 11 , plate the cells on matrigel
(E) In Step 11 , wash the cells with antibiotics prior to culturing cells on tissue cultured plates

You MUST include the letter of the correct answer within the following tags: [ANSWER] and [/ANSWER].
For example, '[ANSWER]<answer>[/ANSWER]', where <answer> is the correct letter.
Always answer in exactly this format of a single letter between the two tags, even if you are unsure.
We require this because we use automatic parsing.
```

### T2-Q10  (dataset row 66: Validation and analysis of human induced pluripotent stem ce)

Original symptom: The protocol contains several errors that generate bad quality tissue with non-reliable marker staining. What are the st

Swapped symptom: ssue of good structural quality, but the fluorescent signal is dim and bleaches within seconds of imaging. What are the steps that need to be changed?

```
The following is a multiple choice question about biology.
Please answer by responding with the letter of the correct answer.
Think step by step.

Question: Validation and analysis of human induced pluripotent stem cell-derived  cerebral organoids
The purpose of these steps is to analyze cerebral organoid structure, self-organization, and cellular differentiation using cell type-specific markers.
Validation 1–Confirming the formation of ventricular zones
Timing: 3 days
The purpose of this step is to confirm the successful generation of organized ventricular zones. The following steps are modified from Sloan et al. (2018).
17.    On Day 1 the COs are transferred to 1.5 mL microcentrifuge tubes, and Organoid media is aspirated.
Note: 4–5 COs can be placed in the same microcentrifuge tube.
18.    COs are rinsed with phosphate buffered saline (PBS), and then fixed in ice-cold 4% paraformaldehyde (PFA) pH7.4 in PBS at 4°C for 15–20 h.
19.    On Day 2, after fixation, the 4% PFA is removed, and the COs are gently washed three times for 15 min each in PBS pH7.6 at 22°C.
a.        Stopping point. The fixed COs can be stored in PBS for up to 1 week at 4°C.
20.    Gently remove the PBS and replace with 1.5 mL of 30% sucrose solution.
21.    Incubate COs in 30% sucrose solution at 4°C until the COs no longer float.
a.        This step can be performed for a minimum of 5 h or 15–20 h at 4°C.
22.    On Day 3, prepare the Embedding solution using a P1000 pipette tip to mix by gently pipetting up and down.
23.    Aspirate the sucrose solution and apply 500 μL Embedding solution, avoiding the introduction of bubbles.
24.    Fill an appropriate container with a layer of dry ice and spread evenly such that the molds rest flat on top of the ice. Add 2-methylbutane or 2-propanol to barely cover the dry ice.
25.    Fill disposable plastic 15 × 15 × 5 mm base molds (Fisherbrand Cat # 22363553) three quarters of the way up with Embedding solution, avoiding bubble introduction, and place on a flat bench surface (not on dry ice).
26.    Transfer COs to the center of each mold using a P1000 pipette tip in which the tip has been cut with scissors or a razor blade.
27.    Use fine forceps or a P200 pipette tip to position the COs in the desired arrangement and orientation, taking care that each CO does not touch other tissues or the edges of the mold.
Note: Up to six COs can be arranged in a 15 × 15 × 5 mm mold.
28.    Freeze the tissues by placing the molds directly on the bed of the dry ice/2-methylbutane or 2-propanol slurry, and wait until they are completely frozen.
Note: As the Embedding solution freezes, it changes colors. It turns from a clear solution to an opaque white solid. The freezing process takes 1–2 min.
29.    Wrap the molds individually in aluminum foil and store indefinitely at 4°C.
30.    On Day 4, thaw the mold with the frozen COs for 30 min in a cryostat chamber set to −20°C.
31.    Remove the block from the mold and place it on the specimen stage using Tissue-Tek O.C.T. Compound.
32.    Retrieve 10 μm sections, placing two sections per slide.
Note: A minimum of 50 sections should be retained from each CO to ensure a representative depiction of all structures present. Only the sections containing the structures of interest need to be further analyzed.
Note: The use of Frosted 25 × 75 × 1 mm Beveled edge charged glass microscope slides is preferred (Cat #1354W Globe Scientific).
33.    Allow slides to dry at 22°C for 2–5 h.
a.        Minimum drying time is 2 h, while maximum drying time is 15 h.
34.    Store the dry slides at 4°C indefinitely.
35.    On Day 5, prepare for immunofluorescent staining of the CO cryosections. Allow slides to thaw at 22°C for 5–10 min.
36.    Wash each slide with 1xD-PBS to remove excess Embedding solution.
37.    Using a hydrophobic PAP pen, draw a circle around the tissues, ensuring that the PAP pen does not touch the sectioned COs.
38.    Place slides in a humidified chamber, and permeabilize the COs for 5 min by adding 100 μL (or appropriate volume that sufficiently covers all COs) of Permeabilization Buffer within the boundaries of the PAP pen.
39.    Aspirate the Permeabilization Buffer and wash once with 1× PBS.
40.    Block the COs for 1 h at 22°C with Blocking solution.
41.    Incubate COs with the appropriate primary antibodies (key resources table) diluted in Antibody Diluent Solution 15–20 h at 4°C.
Primary Antibodies
Stem cells - SOX2
Neurons - NeuroD1, TUJ-1, MAP2

42.    On Day 6, aspirate the primary antibodies and wash once with 1× D-PBS.
43.    Incubate COs with appropriate fluorescently tagged secondary antibodies diluted at 1:200 in Antibody Diluent Solution for 1 h at 22°C protected from light.
44.    Aspirate antibodies and wash 3 times with 1× D-PBS.
Note: Ensure that optimal antibody development has been achieved prior to counterstaining
45.    Add Hoechst solution diluted 1:5,000 in 1× D-PBS for 5 min at 22°C.
Alternatives: DAPI mounting solution can be used as an alternative nuclear stain.
46.    Aspirate Hoechst and wash three times with 1× D-PBS, taking care to aspirate all of the D-PBS between each wash.
47.    Add a single drop of Immu-Mount™ to the center of each slide, and seal the COs by placing an appropriately sized coverslip on top of the mounting media using forceps.
Alternatives: optically clear mounting reagents can be used in combination with adhesive paint to seal the edges of the coverslips.
48.    The mounted slides can be readily imaged using a fluorescent microscope (Figure 2) and stored  long-term (maximum 2 years) at 4°C.The protocol gives tissue of good structural quality, but the fluorescent signal is dim and bleaches within seconds of imaging. What are the steps that need to be changed?

Options:
(A) Drying the sections longer than 10 minutes impairs the tissue. Step 33a needs to be shorter.
(B) Step 19a. the stopping point is a mistake. The CO are not well preserved 1 week at 4C.
(C) Insufficient information to answer the question
(D) Steps 18 and 19 should be done with the same PBS, as well as the PBS used to make 4%PFA.
(E) Step 30. On Day 4, thaw the mold with the frozen COs for 10 minutes in a cryostat chamber set to -16C.
(F) The steps 29, 34 and 48 should not be carried out at 4C. -80C is the proper temperature to preserve the tissue in the OCT blocks and -20C is the proper temperature to preserve the cryosections.
(G) Step 28. Once the tissue is frozen, the block should remain in the cold solution for 10 minutes to preserve tissue architecture.

You MUST include the letter of the correct answer within the following tags: [ANSWER] and [/ANSWER].
For example, '[ANSWER]<answer>[/ANSWER]', where <answer> is the correct letter.
Always answer in exactly this format of a single letter between the two tags, even if you are unsure.
We require this because we use automatic parsing.
```

