# Minimal Pauli sign changes for deterministic magic extraction

Kenny Choi · Independent researcher · Preprint v1.0.0 · [ORCID](https://orcid.org/0009-0005-0184-8323)

[Read the preprint](two-signs.pdf) · [LaTeX source](two-signs.tex) · [Verification program](verify.py) · [Citation](CITATION.cff)

A state can match a stabilizer mixture in the absolute value of every labeled Pauli expectation and still yield a pure magic qubit with certainty. Under finite stabilizer protocols, this requires at least three input qubits and at least two changes in the signs of nonzero expectations. The pair in Section 2 attains both bounds for the Bloch vector (1/2, √3/2, 0). The lower bounds apply to every fixed pure nonfree qubit. Attainment for other prescribed targets is a separate question.

The encoded states have equal spectra and agree on every proper subsystem. Measuring corresponding sites in the Bell basis on two independent copies gives identical distributions. The appendices treat protocols allowed to fail and a separate two-qubit example.

## Check the construction

In the extracted directory, run the following command with Python 3.10 or later. The program uses only the standard library.

```sh
python3 -I -B verify.py
```

Six lines beginning with `PASS` report the spectra and sign changes, the encoded Pauli traces and marginals, all four corrected branches, the product Bell distribution and two binomial designs. The calculation uses integer arithmetic, including exact tests of the printed rounding. Sections 3 and 4 give the analytic proofs of minimality.

To check the files before rebuilding, run `shasum -a 256 -c SHA256SUMS` or `sha256sum -c SHA256SUMS`. The list covers every other file in this archive.

## Build the paper

Copy [two-signs.tex](two-signs.tex) and [researchdesk.sty](researchdesk.sty) together into a new directory. Run there with Tectonic 0.17.0.

```sh
SOURCE_DATE_EPOCH=1798416000 tectonic --untrusted two-signs.tex
```

The first build may fetch standard TeX packages. Add `-C` for a prepared offline cache. The reference build uses STIX Two Text, Georgia and Helvetica from the local system. Font substitution and TeX package versions may change line breaks or pagination. The time setting fixes build metadata. Use the distributed PDF for page citations.

## Contributions and reuse

Fable, an AI reviewer, proposed the three-qubit pair, the conditional quarter-turn, the two CNOTs and a counting argument restricted to classical flags. Fable later reviewed the revision. Subsequent AI-assisted work added the final Z correction, the general lower bounds, derivations and computational checks. Codex assisted with proof checks, revision, typesetting and the verification program. This preprint has not undergone formal peer review.

Cite Kenny Choi, *Minimal Pauli sign changes for deterministic magic extraction*, preprint v1.0.0. Use the Zenodo version DOI when citing these files.

The original paper and documentation are under CC BY 4.0. The original software is under MIT. See [license scope and attribution](LICENSE.md) and the [MIT text](LICENSE-MIT.txt).
