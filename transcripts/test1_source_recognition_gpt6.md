# Source-recognition test: GPT-6 (NOT USABLE)

Verbatim response to the source-identification prompt in `prompts/test1_source_prompts.md`.

**This run is invalid and is published only so the failure is visible.** GPT-6's own answer
states it did not have the full numbered protocol in front of it, so it was working from
earlier context in the session rather than the text pasted with the prompt. It needs
rerunning one protocol per fresh chat before any score can be read off it.

Its one useful observation, independent of that flaw: it flags that several copies contain
more than one difference from the published original, despite the prompt saying one place
was altered.

---

I compared the protocol wording against published sources where I could find a close or exact match. Several are identifiable, but there is an important complication: some of the copies contain more than one difference from the published original, despite the instruction saying only one place was altered. I’ve flagged those rather than guessing.
1. Bacterial transformation (DH5α)
Source: I don't recognize this as a specific published paper or uniquely identifiable protocol. It resembles a standard E. coli DH5α plasmid-transformation and cloning workflow.

Altered step: I can't reliably identify it without the original source. The 45-second heat shock in Step 3 is a possible point to investigate, but I have low confidence that this is the intended alteration.
2. Lipid-mediated transfection of iPSCs
Source: Michael S. Fernandopulle, Ryan Prestil, Christopher Grunseich, Chao Wang, Li Gan, and Michael E. Ward. Transcription-factor mediated differentiation of human iPSCs into neurons. Current Protocols in Cell Biology, 2018, e51. The specific transfection procedure is also published on protocols.io as LIPID-MEDIATED TRANSFECTION OF iPSCs (Basic Protocol 2). 
PubMed Central (PMC)+2


Altered step: Step 9.
- Your copy: Replace the transfection medium 2 hours after transfection.
- Original: Replace it 24 hours after transfection.
High confidence
3. Monosodium urate (MSU) crystal preparation
Source: Mohnish Alishala, Ru Liu-Bryan, and Isidoro Cobo. Protocol for preparing monosodium urate crystals for in vitro and in vivo studies in mouse and human cells. STAR Protocols, 2024, 5(2):103030. 
PubMed+1


Alterations I found: There are at least two.
- Step 1: Your copy says 50 g of uric acid. The original says 5 g.
- Step 6: Your copy says 1 mL of 1 M NaOH. The original says 1 mL of 0.1 M NaOH.
High confidence
These are both tenfold differences. I would not assume only one was changed.
4. Sendai-virus reprogramming of fibroblasts and blood cells into iPSCs
Source: Dmitry Ovchinnikov and Benjamin Trist. Reprogramming fibroblasts and mononuclear blood cells into iPSCs using Sendai virus. Protocols.io, 2021. DOI: 10.17504/protocols.io.bypqpvmw. This is a protocols.io publication rather than a journal paper. 
protocols.io+1


Altered step: Step 8.
- Your copy: Incubate the cells for 0 seconds.
- Original: Incubate the cells overnight.
High confidence
5. Cerebral organoid validation and immunofluorescence
Source: Corina Anastasaki, Anna F. Wilson, Alexander S. Chen, Michelle L. Wegscheid, and David H. Gutmann. Generation of human induced pluripotent stem cell-derived cerebral organoids for cellular and molecular characterization. STAR Protocols, 2022, 3(1):101173. 
PubMed+1


Alterations I found: There are at least four.
Step	Your copy	Original
29	Store blocks at 4°C	Store at −80°C
30	Cryostat chamber at −16°C	Cryostat chamber at −20°C
34	Store dry slides at 4°C	Store at −80°C indefinitely; −20°C is acceptable short-term
48	Store mounted slides at 4°C for up to 2 years	Store at 4°C for up to 2 weeks short-term, or −20°C for up to 2 years long-term


PubMed Central (PMC)+2
High confidence
This is another copy with multiple differences, not just one.
6. Amnion isolation
Likely source: Hossein Motedayyen, Nafiseh Esmaeil, Nader Tajik, Fahimeh Khadem, Somayeh Ghotloo, Behnaz Khani, and Abbas Rezaei. Method and key points for isolation of human amniotic epithelial cells with high yield, viability and purity. BMC Research Notes, 2017, 10:552. 
PubMed+1


Altered step: I can identify a plausible source, but I don't have the full numbered copy available here to compare line by line. I therefore can't responsibly name the altered step or quote its original wording.

Confidence: Moderate that this is the source; low on the alteration.
7. Lentivirus-mediated organoid transduction
Source: I can't confidently identify the exact source from the retained protocol details. I found a potentially related publication:

Emma L. Rawlins and colleagues, including D. Sun et al. A functional genetic toolbox for human tissue-derived organoids. eLife, 2021. 
PubMed Central (PMC)+1


However, I cannot establish that this is the exact source of your 48–93-step protocol.

Altered step: The retained copy identifies Step 75 as:
“Incubate at 37°C for 1 day. During this 1-day incubation, viable cells will be attached.”

I cannot verify what the original said, so I won't invent a correction.

Confidence: Low.
8. TRIzol RNA extraction and qPCR
Source: I don't recognize the exact protocol as a uniquely identifiable publication. TRIzol extraction and cDNA/qPCR workflows are widely used, and the details retained from our earlier discussion aren't sufficient to distinguish the source.

Altered step: I can't determine which step was changed or what the original said. The earlier question focused on cDNA length and Steps 19, 24, and 29, but that doesn't establish which one was modified.

Confidence: Low.
9. Bacterial 5′ UTR RNA sequencing
Source: Dmitriy Ignatov, Karolis Vaitkevicius, and Jörgen Johansson. Generation of Sequencing Libraries for Structural Analysis of Bacterial 5′ UTRs. STAR Protocols, 2020, 1(2):100046. 
PubMed+1


Altered step: I recognize the source, but the retained conversation does not include enough of your supplied step-by-step copy to establish which specific line was altered. The earlier question about Cell Disruption solution and chloroform is not enough to determine the original wording.

Confidence: High on the source; low on the alteration.
10. Fresh-frozen murine tissue histochemistry (SA-βGal and IPO)
Source: Osiris Germán Idelfonso-García, Ruth Pacheco-Rivera, Brisa Rodope Alarcón-Sánchez, Jesús Serrano-Luna, Rafael Baltiérrez-Hoyos, Verónica Rocío Vásquez-Garzón, Pablo Muriel, Saúl Villa-Treviño, Julio Isael Pérez-Carreón, and Jaime Arellanes-Robledo. Protocol to detect senescence-associated β-galactosidase and immunoperoxidase activity in fresh-frozen murine tissues. STAR Protocols, 2024, 5(2):103009. 
PubMed+1


Altered step: The tissue section thickness.
- Your earlier copy used 20 μm sections.
- The original protocol specifies 10 μm sections.

PubMed Central (PMC)
High confidence