# Minimal Pauli sign changes for deterministic magic extraction

**Kenny Choi · Preprint v1.0.0 · 28 December 2026** · [ORCID](https://orcid.org/0009-0005-0184-8323)

[Read the preprint](companion/two-signs.pdf) · [Zenodo record and files](https://doi.org/10.5281/zenodo.25722617) · [LaTeX source](companion/two-signs.tex) · [Verification program](companion/verify.py)

Can a state match a stabilizer mixture in the magnitude of every labeled Pauli expectation and still yield a fixed pure magic qubit with certainty? Under finite stabilizer protocols, **three input qubits and two sign changes are jointly minimal**. The lower bounds hold for every fixed pure nonfree qubit. The pair in Section 2 attains both for the Bloch vector (1/2, √3/2, 0). The two states have the same spectrum and all the same proper marginals. Product Bell measurements on two independent copies give identical distributions.

## Check the construction

From the repository root, run the verifier with Python 3.10 or later. It uses only the standard library.

```sh
cd companion
python3 -I -B verify.py
```

Six `PASS` lines cover the spectra, Pauli signs, marginals, corrected output on all four branches, product Bell probabilities and two binomial calculations. The proofs of the lower bounds are in Sections 3 and 4. Appendix A shows what changes if a protocol can fail.

The nine files in [companion/](companion/) reproduce the published ZIP contents byte for byte. The [checksums](companion/SHA256SUMS) cover the other eight files. See the [build instructions](companion/README.md#build-the-paper) to typeset the preprint.

## Citation

Choi, Kenny (2026). *Minimal Pauli sign changes for deterministic magic extraction* (v1.0.0) [Preprint]. Zenodo. [https://doi.org/10.5281/zenodo.25722617](https://doi.org/10.5281/zenodo.25722617). See [CITATION.cff](CITATION.cff).

## Contributions and licenses

Fable, an AI reviewer, proposed the three-qubit pair, the conditional quarter-turn, the two CNOTs and a counting argument restricted to classical flags. Fable later reviewed the revised draft. Subsequent AI-assisted work added the final Z correction, the general lower bounds, derivations and computational checks. Codex assisted with proof checks, revision, typesetting and the verification program. This preprint has not undergone formal peer review.

The original paper and documentation use CC BY 4.0. The original verification program and LaTeX package code use the MIT License. See the [license scope and attribution](companion/LICENSE.md) and [MIT notice](companion/LICENSE-MIT.txt). Third-party material retains its own terms.
