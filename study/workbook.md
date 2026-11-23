# From chromosome to claim

Read each question before opening its answer. The numbers below are illustrative teaching data.

## 1 · DNA replication and chromosome ends

DNA polymerases extend a pre-existing 3′ end. On the lagging strand, removal of a terminal RNA primer can leave a gap without an upstream end to extend. Processing at chromosome ends also contributes to the final overhang. Telomerase carries an RNA template and extends the G-rich DNA strand. Conventional synthesis can then fill part of the complementary strand.

**Concept breaker.** Two populations have the same mean telomere length. Can their shortest chromosome ends differ?

<details><summary>Work the example</summary>

Lengths 100, 300 and 500 have the same mean as 290, 300 and 310. A mean misses the shortest end. Ask for a distribution and the number of independent cultures before interpreting a change in protection.
</details>

## 2 · Chromatin and transcription

A promoter's accessibility can influence transcription. Binding, initiation, processing and RNA loss each intervene between accessible DNA and the number of mature transcripts counted.

```mermaid
flowchart TD
 A[Accessible promoter] --> B[Initiation]
 B --> C[Precursor RNA]
 C --> D[Mature RNA pool]
 E[RNA decay] -->|depletes| D
 D --> F[Measured abundance]
 G[Library sampling] --> F
```

**Concept breaker.** Mature RNA doubles. Must initiation have doubled?

<details><summary>Check the inference</summary>

At steady state abundance equals synthesis rate divided by decay rate. A synthesis rate of 10 molecules/min and a decay constant of 0.1/min give 100 molecules. Halving the decay constant gives 200 at the same synthesis rate. A nascent-RNA measurement helps distinguish the explanations.
</details>

## 3 · RNA processing and translation

Alternative splice junctions can distinguish transcripts that share most exons. Ribosomes read coding RNA in triplets. Steady-state protein abundance also depends on synthesis and turnover.

**Concept breaker.** Reads over a shared exon rise from 40 to 80. Which isoform increased?

<details><summary>Check the inference</summary>

Shared reads cannot resolve that question. Look for isoform-specific junction evidence, library depth and replicate consistency. If neither isoform has uniquely covered sequence, report gene-level abundance.
</details>

## 4 · Protein structure and confidence

A residue's local predicted environment and the relative placement of domains answer different questions. In AlphaFold models pLDDT summarizes local confidence. A PAE entry estimates positional error for one residue when the model is aligned on another.

**Concept breaker.** Both domains have local confidence above 90. The cross-domain PAE is 22 Å. Is their relative angle well established?

<details><summary>Check the inference</summary>

The local folds are plausible. The cross-domain estimate leaves substantial uncertainty in their placement. Describe each fold independently and qualify claims that depend on the angle. Compare with an experimental assembly where available.
</details>

## 5 · From molecular association to mechanism

A structure supplies spatial constraints for the captured state. Activity assays report chemistry or motion over time. A component can affect recruitment, assembly, residence time or catalysis.

**Concept breaker.** A complex binds at a chromosome end, and its abundance correlates with extension. What is still missing?

<details><summary>Check the inference</summary>

Binding alone cannot distinguish recruitment from catalysis. Compare observations of occupancy and product formation in matched conditions. A change in product per occupied complex would help separate these explanations.
</details>

## 6 · Replication and uncertainty in a figure

The experimental unit is the independently sampled or assigned unit. Measurements nested within a culture describe that culture in greater detail.

**Concept breaker.** Three cultures contribute 100 cells each. What should a plot comparing culture-level conditions show?

<details><summary>Check the inference</summary>

Display cells grouped by culture and the three culture summaries. Treating all 300 cells as independent replications of a culture-level treatment understates uncertainty. State whether the cultures were independently prepared and what the error bars summarize.
</details>

Continue with the [free structure practical](practical.md) and [journal club](journal-club.md). For background, consult the free [Molecular Biology of the Cell textbook](https://www.ncbi.nlm.nih.gov/books/NBK21054/) and [AlphaFold DB documentation](https://alphafold.ebi.ac.uk/faq).
