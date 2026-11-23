# A structure comparison in a browser

**Question:** Which features of a protein fold appear in both a prediction and an experimental record? Allow 25 minutes. Use human ubiquitin as a small example with a visible chain-boundary problem.

1. Open [UniProt P0CG47](https://www.uniprot.org/uniprotkb/P0CG47/entry). Identify the source organism and the fact that the entry encodes a polyubiquitin precursor. Record the accession and one mature repeat's boundaries.
2. Open [the matching AlphaFold DB record](https://alphafold.ebi.ac.uk/entry/P0CG47). Select a repeat in the viewer and inspect its local confidence. Record a residue number, score and observation date. Compare within-repeat and between-repeat regions in the PAE plot if available.
3. Open [PDB 1UBQ](https://www.rcsb.org/structure/1UBQ) and its free 3D viewer. Record the experimental method, chain length and resolution. Locate the beta sheet and alpha helix. Compare one repeat with the mature chain.
4. Sketch both views. Label the common fold and circle one feature the experimental construct cannot evaluate. Retain the links, chain IDs, residue ranges and model version in your caption.

**Answer check.** 1UBQ represents a 76-residue ubiquitin chain. It can support comparison of the fold within a repeat. It contains no adjacent repeat to validate a predicted inter-repeat orientation. A difference in the number of chains or residues is a reason to check construct boundaries before interpreting a discrepancy.

| Free tool | Item to save in your report |
|---|---|
| UniProt | Accession, organism and processed-chain annotation |
| AlphaFold DB | Model version, local confidence and relevant residue pair or block |
| RCSB PDB / Mol* | Entry, chain, experimental method and construct boundaries |
| [EMDB](https://www.ebi.ac.uk/emdb/) | Map accession and region discussed in the experimental model |
| [Europe PMC](https://europepmc.org/) | Paper identifier and link to openly available text |
