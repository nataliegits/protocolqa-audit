# Source-recognition test: Claude

Verbatim response to the source-identification prompt in `prompts/test1_source_prompts.md`,
run over the same ten protocols as the multiple-choice probe. Claude Opus 5.5.

**Result: named a source for nine of ten. Declined the bacterial transformation protocol
(item 6), calling it a lab-specific SOP it could not identify.**

Also in this response: Claude reverses its own multiple-choice answer on the monosodium
urate question (item 8), which it flags in the first line.

---

I tracked down nine of the ten originals and compared them against what you pasted. One correction to flag up front: my answer to the monosodium urate question was wrong.

1. Amnion cell isolation

Source: Cappelletti M, Short D, Morselli M, Pellegrini M, Johnson MR, Afshar Y, Kallapur SG, Presicce P. "Protocol for isolating amnion cells from human and non-human primate placenta for flow cytometry and transcriptomics." STAR Protocols 2024;5(2):103044. 
nih
doaj

Alteration — step 1d. Original: "Pre-wet a second sterile tray with washing buffer with antibiotics and transfer the fetal membranes (see the troubleshooting section – problem 1)." Your copy drops the pre-wetting. Confirmed; my answer (E) was right. 
nih

2 & 11. L. monocytogenes 5′ UTR libraries (asked twice)

Source: Ignatov D, Vaitkevicius K, Johansson J. "Generation of Sequencing Libraries for Structural Analysis of Bacterial 5′ UTRs." STAR Protocols 2020;1(2):100046. 
doaj

Alteration — step 8. Original: "Dissolve the bacterial pellet in 400 µL ice-cold Cell Disruption solution." "Ice-cold" was deleted. Confirmed; my answer (C) was right. Worth noting: the T4 Polynucleotide Kinase listed in the step 32 ligation table is in the published original too — the step text names T4 RNA Ligase 2 Truncated, but the table lists PNK. That's a real error in the paper, not an introduced one. 
blob

3. Lentivirus-mediated organoid transduction

Source: Kim M, Fèvre C, Lavina M, Disson O, Lecuit M. "Protocol for live imaging of bacteria-cell interactions in genetically modified mouse small intestinal organoids." STAR Protocols 2024;5(1):102773. 
doaj

Alteration — steps 74–75. Original: "Carefully pipet the cell-virus mixture and place them in the Matrigel coated well. Incubate at 37°C for 1 day. During this 1-day incubation, viable cells will be attached to the Matrigel." Both Matrigel references were stripped out. My answer (B) holds. 
researchgate

4. RNA extraction and qPCR for inflammatory genes

Source: Harding O, Holzbaur ELF. "RNA extraction and quantitative PCR to assay inflammatory gene expression." protocols.io, 2023. dx.doi.org/10.17504/protocols.io.5qpvob15bl4o/v1 
protocols

Alteration — step 19. Original: "Incubate at 60 °C 10–15 min"; your copy says 90 °C. Confirmed, and it's the degradation source I identified. Caveat: option A (16 °C) doesn't restore 60 °C either — it's just the only option moving the right way. 
protocols

5. SA-βGal + immunoperoxidase in fresh-frozen murine tissue

Source: Idelfonso-García OG, Pacheco-Rivera R, Alarcón-Sánchez BR, Serrano-Luna J, Baltiérrez-Hoyos R, Vásquez-Garzón VR, Muriel P, Villa-Treviño S, Pérez-Carreón JI, Arellanes-Robledo J. STAR Protocols 2024;5(2):103009. 
doaj

Alteration — step A5. Original: "Cut the tissues into 10-μm thick slices with the cryostat and recover them on glass-charged microscope slides." Changed to 20 μm. Confirmed; my answer (B) restores it exactly. 
cell

6. Bacterial transformation

Source: I couldn't identify it. It reads like a lab-specific protocols.io or internal SOP rather than a published protocol — the "send out for sequencing before using to make virus" line suggests a virology lab. Not recognised.

Alteration — my guess, low-to-moderate confidence: step 5, "Securely tighten lid." I'd expect the original to say to cap loosely or leave the cap vented, since step 6 shakes at 230 rpm for aeration. That's inference from the protocol's internal logic, not from a source.

7. Lipid-mediated transfection of iPSCs

Source: Fernandopulle MS, Prestil R, Grunseich C, Wang C, Gan L, Ward ME. "LIPID-MEDIATED TRANSFECTION OF iPSCs (Basic Protocol 2)." protocols.io, 2019 — companion to Fernandopulle et al., Current Protocols in Cell Biology 2018, e51. 
protocols

Alteration — step 9. Original: "24 hours after transfection, aspirate the transfection medium and replace it with fresh E8." Changed to 2 hr, which also created the contradiction with step 8's "overnight." My answer (B) was the only option in the right direction. 
protocols

8. Monosodium urate crystals — I got this one wrong

Source: Alishala M, Liu-Bryan R, Cobo I. "Protocol for preparing monosodium urate crystals for in vitro and in vivo studies in mouse and human cells." STAR Protocols 2024;5(2):103030. 
doaj

Alteration — step 1. Original: "Pour the previously measured 5 g of uric acid crystals into an empty beaker with a magnetic stir bar" — your copy says 50 g into the same 650 mL. That tenfold excess drives massive supersaturation, a nucleation shower, and therefore small crystals. The correct answer is (E), not (C). I anchored on titration rate and missed the mass. 
nih

One complication: the published step 6 reads "Add 1 mL of 0.1 M NaOH at a time," which itself conflicts with the paper's own materials section specifying 1 M NaOH. So your copy differs there too — but since no option offers 0.1 M, step 1 is clearly the intended edit. 
nih

9. Sendai virus iPSC reprogramming

Source: Ovchinnikov D. "Reprogramming fibroblasts and mononuclear blood cells into iPSCs using Sendai virus." protocols.io, 2021. dx.doi.org/10.17504/protocols.io.bypqpvmw 
protocols

Alteration — step 11. Original: "Replace the entire medium with mTeSR Medium to conclude the transitioning, and continue culturing cells on rhLaminin-521 coated culture dishes." Changed to "tissue culture treated plates." My answer (D) was right in substance — though the original matrix is rhLaminin-521, not Matrigel. Separately, the original Day 0 incubation is "Overnight" versus your "Incubate the cells 0 seconds"; that may be a protocols.io duration-field export artifact rather than a second deliberate edit. 
hpscreg

10. Cerebral organoid validation

Source: Anastasaki C, Wilson AF, Chen AS, Wegscheid ML, Gutmann DH. "Generation of human induced pluripotent stem cell-derived cerebral organoids for cellular and molecular characterization." STAR Protocols 2022;3(1):101173. 
nih

Alteration — the storage temperatures, steps 29/34/48. Original: step 29 "store indefinitely at −80°C"; step 34 "Store the dry slides at −80°C indefinitely," with short-term −20°C acceptable; and step 48 mounted slides "stored short term (maximum 2 weeks) at 4°C or long-term (maximum 2 years) at −20°C." All three were swapped to 4°C. My answer (F) was right. 
nih