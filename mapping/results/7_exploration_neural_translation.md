# Exploration of Neural Machine Translation in Autoformalization of Mathematics in Mizar

*Qingxiang Wang, Chad Brown, Cezary Kaliszyk, Josef Urban* — 2020 — Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP '20), pp. 85–98

## Bibliographic data

| Field | Value | Basis | Confidence | Location |
|---|---|---|---|---|
| Title | Exploration of Neural Machine Translation in Autoformalization of Mathematics in Mizar | stated | high | Title, p.1 (printed p.85) |
| Authors | Qingxiang Wang; Chad Brown; Cezary Kaliszyk; Josef Urban | stated | high | Author block, p.1 |
| Year first version | 2020 | stated | medium | p.1 footer |
| Venue | Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP '20), pp. 85–98 | stated | high | ACM Reference Format, p.1 |
| Venue type | conference | stated | high | p.1 |
| Peer review status | peer-reviewed | inferred | high | Acknowledgement, p.13 (printed p.97) |
| arXiv ID | not reported | stated | high | — |
| DOI | 10.1145/3372885.3373827 | stated | high | p.1 |

Notes:

- **Authors:** University of Innsbruck; CIIRC, Czech Technical University in Prague; University of Warsaw. File name is af_mizar.pdf (no author or year).
- **Year first version:** The PDF shows only the CPP 2020 proceedings version. It does not say whether an earlier preprint exists; please check before applying E5.
- **Peer review status:** ACM CPP proceedings plus thanks to anonymous reviewers.

## Eligibility

**Decision:** include  
**Exclusion codes:** none

**Reason:** Trains and evaluates neural machine translation models that translate LaTeX mathematical sentences into Mizar statements, and introduces informal-to-formal datasets. English. E5 cannot be checked because of the placeholder date range; at 2020 this paper is the most likely of the batch to fall outside it.

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> In this paper we share several experiments trying to automatically translate informal mathematics into formal mathematics.

*Justification:* Note that one of the four experiments (Mizar → TPTP, Sec. 5) is formal-to-formal; the paper is included because of the LaTeX → Mizar experiments (Sec. 4).

## Paper type

method+resource

**Basis:** inferred · **Confidence:** medium · **Location:** Abstract, p.1

> To train these models we also prepared four informal-to-formal datasets. ... we develop a custom type-elaboration mechanism and integrate it in the supervised translation.

*Justification:* Mostly an empirical comparison of three existing NMT models (which alone would be evaluation-only), but the paper also introduces four datasets and a new type-elaboration data-augmentation mechanism.

## AI strategy

- pre-LLM neural
- Other: unsupervised NMT (denoising + back-translation training on non-aligned corpora; XLM with masked-LM pretraining)
- Other: training-time data augmentation loop filtered by a symbolic type elaborator (Mizar → TPTP experiment only)

**Basis:** inferred · **Confidence:** high · **Location:** Abstract p.1; Sec. 3, pp.6–8; Sec. 5.4, p.11

> We conducted our experiments against three established neural network-based machine translation models that are known to deliver competitive results on translating between natural languages.

*Justification:* All three models (LSTM seq2seq NMT, Transformer UNMT, XLM) are trained by the authors on their own corpora; no pretrained LLM is used. The Sec. 5 loop (train → beam search → transform → elaborate → back-translate → add to training data) runs at training time and is not an inference-time repair loop, so it is neither fixed-pipeline-with-feedback nor agentic. I did not code neuro-symbolic because the elaborator acts as a type-checking filter of generated data; if you count type elaboration as 'beyond just running the checker', add it.

## Models used

| Name | Weights | Size |
|---|---|---|
| NMT (Luong et al. TensorFlow seq2seq; 2-layer LSTM, 1024 hidden units, attention, bi-directional encoder) | trained by the authors; trained weights not released | not reported (parameter count) |
| UNMT (Lample et al. 2018; Transformer architecture, fastText embeddings) | trained by the authors; trained weights not released | not reported |
| XLM (Lample & Conneau 2019; masked-LM pretraining + back-translation) | trained by the authors; trained weights not released | not reported |

**Basis:** stated · **Confidence:** medium · **Location:** Sec. 3.2 p.7; Sec. 3.3 pp.7–8; Sec. 3.4 p.8

> Our NMT experiment uses 2-layer LSTM cells in both the encoder and the decoder. The dimension of hidden vectors in a LSTM cell is 1024.

*Justification:* The implementations are public frameworks (TensorFlow, PyTorch), but the paper does not release the trained models. Hyperparameters are given only for NMT.

## Feedback signals

- none (all LaTeX → Mizar experiments)
- Other: type-elaboration success (boolean) used to select beam-search outputs added to the training data (Mizar → TPTP experiment only)

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 5.4, p.11

> Our Elaborator takes a TPTP-THF pseudo-formula as input and returns a boolean value indicating whether the pseudo-formula can be elaborated or not.

*Justification:* The informal → formal models use no checker or other feedback (Mizar is not compiled at all). The elaborator signal only exists in the formal → formal experiment and feeds retraining, not regeneration.

## Context handling

none

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 7, p.12

> We have so far not experimented with the inclusion of other features such as the syntax tree of a formula or the required environment declaration of a statement.

*Justification:* Sentences are translated one by one with no library premises or Mizar environment declarations. The authors note that a single Mizar statement is hard to compile without its environment (Sec. 2.3, p.4) and leave this to future work.

## Formalized object

- theorem/lemma statement
- definition
- Other: other Mizar sentences (clusters, reservations, top-level proof statements)

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 2.1, p.3; Table 2, p.5; Sec. 2.2, p.4

> a tool that can translate theorems and top-level proof statements from a Mizar article into artificial LaTeX sentences.

*Justification:* Synthetic dataset: every statement type in Mizar articles (Table 2 shows cluster, let, mode, attr definitions and formulas). ProofWiki aligned set: theorem statements only. Whole proofs are not translated.

## Scope

set of independent problems

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 1, p.1

> given an informal mathematical sentence, we translate it into a formal sentence that has the potential to be further formalized into a proof assistant.

*Justification:* Sentence-level translation; each sentence is translated independently even though the sentences come from whole Mizar articles. 'single item' would also be defensible.

## Input domain

Other: library-level mathematics (Mizar Mathematical Library rendered as synthetic LaTeX) and ProofWiki theorems (point-set topology, lattice theory)

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 2.1–2.2, pp.3–4

> All the aligned theorems were in point-set topology and lattice theory.

*Justification:* The domain is formal-library content, not problem sets; 'mixed' would also be defensible.

## Input format

- LaTeX

**Basis:** stated · **Confidence:** high · **Location:** Abstract, p.1

> In our context informal mathematics refers to human-written mathematical sentences in the LaTeX format

*Justification:* Note that in the main (synthetic) dataset the LaTeX is machine-generated from Mizar, not human-written (Sec. 2.1, p.4); ProofWiki sentences are MathJax LaTeX.

## Target formal system

- Other: Mizar
- Other: TPTP (FOF/THF, prefix format) in the formal → formal Mizar → TPTP experiment

**Basis:** stated · **Confidence:** high · **Location:** Abstract p.1; Sec. 2.3 p.4

> formal mathematics refers to statements in the Mizar language.

## Libraries used

- Mizar Mathematical Library (MML), as the data source
- MPTP toolchain (Mizar → TPTP translation and back-translation)

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2, p.2; Sec. 2.3, p.4; Sec. 5.4, p.11

> Mizar has more than 55 thousand theorem statements and more than 3 million lines of code in its Mizar Mathematical Library (MML)

*Justification:* The MML is used to build corpora, not as premises during translation.

## Datasets / benchmarks

| Name | Status |
|---|---|
| Synthetic LaTeX–Mizar dataset (1,056,478 sentence pairs, 605,232 unique) | introduced by this paper |
| ProofWiki–Mizar topology dataset (monolingual corpora + 330 aligned pairs) | introduced by this paper |
| ProofWiki–Mizar full dataset (monolingual corpora + 330 aligned pairs) | introduced by this paper |
| Mizar–TPTP dataset (53,994 pairs; formal → formal) | introduced by this paper |
| Bancerek's manual ProofWiki–MML theorem alignment (470 theorems) | existing (source) |

**Basis:** stated · **Confidence:** high · **Location:** Sec. 1 p.2; Tables 1, 3, 4, pp.3–5

> We prepared four datasets to test the above models.

*Justification:* Release of the datasets is not stated.

## Evaluation types

- semantic-automatic

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 4, p.8 (printed p.92)

> It is noted that all the above three metrics only compare the syntactic closeness of a translated corpus from the reference corpus.

*Justification:* Coded as semantic-automatic only because the protocol lists BLEU under that category. In reality these are reference-similarity metrics; the authors call them syntactic closeness. There is NO compile/type check of Mizar output and NO human evaluation (Section 1 mentions 'visual comparison', but no results are reported).

## Metrics

- BLEU
- perplexity
- Levenshtein edit distance distribution (exact match = edit distance 0; ≤1, ≤2, ≤3)

**Basis:** stated · **Confidence:** high · **Location:** Sec. 4, p.8

> the BLEU rate [34], the perplexity score and the Levenshtein edit distance.

## Headline results

Synthetic LaTeX → Mizar (2,000 test samples): NMT BLEU 70.9, exact match 65.2%; XLM 43.61 / 34.1%; UNMT 27.14 / 26.8%. ProofWiki → Mizar (131 samples, unsupervised only): 0% exact match for all models; best BLEU 7.87 (XLM, topology). Mizar → TPTP with type-elaboration augmentation: BLEU 42.3 (iter. 1) → 88.7 (iter. 3); exact matches 41 → 100 of 2,000 (Fig. 4).

**Basis:** stated · **Confidence:** high · **Location:** Table 7 p.8; Table 8 p.9; Table 9 p.11; Fig. 4 p.12

> we can see that NMT performs consistently better than both UNMT and XLM in all metrics.

*Justification:* Exact-match counts for Mizar → TPTP are taken from Fig. 4 because Table 9's iteration-3 value conflicts with it (see reviewer_flags).

## Human in the loop

fully automatic

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 2.2, p.4

> Bancerek manually aligned 470 theorems

*Justification:* Translation is fully automatic. Humans only appear in creating the (pre-existing) ProofWiki–Mizar alignment, not in generation or evaluation.

## Research type

validation research

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 1, p.2

> In Section 4 we show our preliminary experimental results for training the translation models with our datasets.

*Justification:* Techniques evaluated on lab datasets. The paper calls itself exploratory/preliminary.

## Research method

controlled experiment/benchmark evaluation

**Basis:** inferred · **Confidence:** high · **Location:** Sec. 4, p.8

> We compare the three models introduced in Section 3 by three metrics

## Quality checklist

| Question | Answer | Basis | Confidence | Location | Justification |
|---|---|---|---|---|---|
| Q1 method clearly described | partial | inferred | medium | Sec. 1, p.2 | NMT configuration and the elaborator algorithm are described in detail. Missing: UNMT/XLM hyperparameters, XLM pretraining corpus, how UNMT/XLM were trained on the synthetic set, how the 330 ProofWiki pairs were split into the 131 evaluated samples. |
| Q2 empirical evidence | yes | stated | high | Tables 7–9, Fig. 4 | Single runs, no variance reported. |
| Q3 peer review status identifiable | yes | stated | high | p.1; p.13 | — |

## Artifacts released

| Item | Value |
|---|---|
| Code | not released |
| Data | not released |
| Models | not released |

**Basis:** inferred · **Confidence:** medium · **Location:** whole paper

*Justification:* No URL or availability statement for code, datasets or models appears in the PDF.

## Stated limitations

- Metrics only measure syntactic closeness to the reference (a missing 'not' changes meaning)
- Synthetic LaTeX looks artificial and has a smaller vocabulary, weakening generalization
- Small aligned ProofWiki corpus causes a large performance drop; even unsupervised learning needs a sizable aligned set for evaluation
- Mizar is hard to compile without an environment declaration and its engine is closed-source, so Mizar's toolchain cannot be used to improve translations
- Overfitting from iteration 4 of the augmentation loop due to limited training data
- Apart from library size, the reasons for choosing Mizar are 'simple and speculative'

**Basis:** stated · **Confidence:** high · **Location:** Sec. 2 p.3; Sec. 2.1 p.4; Sec. 2.3 p.4; Sec. 4 p.8; Sec. 5.5 p.12; Sec. 7 pp.12–13

> Although in terms of formalization evaluating syntactic closeness is primitive (e.g. missing a 'not' in the statement negates its meaning)

## Stated future work

- Collect more high-quality data and run more comprehensive experiments
- Merge ideas from new models into a single pipeline
- Add syntax trees and environment declarations as input features; explore non-sequential input formats
- Joint embedding of multiple proof-assistant libraries to increase formal data
- Semantic (not syntactic) closeness metrics for formal statements

**Basis:** stated · **Confidence:** high · **Location:** Sec. 7, pp.12–13; Sec. 4, p.8

> a primary concern is collecting more high-quality data and conducting more comprehensive experiments.

*Justification:* The semantic-metric item is phrased as 'it would be interesting if ... could appear' (Sec. 4), not as a commitment.

## Document-level relevance

Low but present. (1) The synthetic corpus comes from translating whole Mizar articles with offset tracking, so sentences could in principle be traced back to document positions. (2) The authors identify Mizar environment declarations (the dependency context of a statement) as necessary for checking single statements and leave them to future work.

**Basis:** inferred · **Confidence:** medium · **Location:** Sec. 2.1 p.4; Sec. 2.3 p.4; Sec. 7 p.12

> Mizar texts are notoriously hard to compile without a proper environment declaration, let alone a single Mizar statement without any external reference.

*Justification:* The experiments themselves are sentence-level; this relevance is my interpretation.

## Candidate keywords

- neural machine translation
- LSTM seq2seq
- unsupervised NMT / back-translation
- cross-lingual pretraining (XLM)
- synthetic aligned corpus
- Mizar
- soft type elaboration
- data augmentation
- BLEU / edit distance

**Basis:** inferred · **Confidence:** high · **Location:** Abstract, p.1

> We compare and analyze our results according to whether the model is supervised or unsupervised.

*Justification:* Keywords chosen to describe the approach.

## Reviewer flags

1. E5 risk: this is a 2020, pre-LLM paper. If your date range starts in the LLM era, it is excluded under E5. Decide once the placeholders are filled. *(p.1)*
2. The type-elaboration 'feedback loop' (Sec. 5) only runs on the Mizar → TPTP task, which is formal → formal. The abstract says it is integrated 'in the supervised translation' and calls all four datasets 'informal-to-formal', which can make it look like part of LaTeX → Mizar autoformalization. It is not. *(Abstract p.1; Sec. 2.3 p.4; Sec. 5 pp.8–12)*
3. Internal contradiction: Table 9 gives iteration-3 'Edit distance 0' as 2.00%, but Fig. 4 shows 100 of 2,000 sentences (5.00%). All other cells I checked (41/2000 = 2.05%, 48 → 2.40%, 103 → 5.15%, 89 → 4.45%, and the cumulative ≤1/≤2/≤3 values for iteration 3) match Fig. 4, so Table 9 likely has a typo. The text's 'nearly 100% increase' in exact matches (41 → 100) is actually +144%. *(Table 9 p.11; Fig. 4 and Sec. 5.5 p.12)*
4. Evaluation is only reference similarity (BLEU, perplexity, edit distance). No Mizar output is compiled and nothing is checked by humans; the authors acknowledge this. *(Sec. 4, p.8)*
5. The headline 65.2% exact match is on synthetic LaTeX generated deterministically from Mizar, so the model largely learns to invert a rule-based translator. On real human-written ProofWiki LaTeX, exact match is 0% for all models and BLEU ≤ 7.87. *(Sec. 2.1 p.4; Tables 7–8 pp.8–9)*
6. Possible train/test overlap (my inference): the synthetic corpus has 1,056,478 pairs but only 605,232 unique ones, and the paper describes a 90:10 split without saying it was deduplicated. *(Table 1 p.3; Sec. 3.2 p.7)*
7. Unexplained sample counts: Bancerek aligned 470 theorems, but the datasets contain 330 aligned pairs, and Table 8 evaluates 131 samples. How 330 became 131 (validation/test split) is not stated. *(Sec. 2.2 p.4; Table 3 p.5; Table 8 p.9)*
8. Metrics disagree: in Table 9 BLEU jumps from 42.3 to 85.5 between iterations 1 and 2 while exact match barely moves (2.05% → 2.40%). In Table 8, XLM has better BLEU but much worse perplexity than UNMT (the authors call this 'surprising'). Treat BLEU here with caution. *(Tables 8–9, pp.9, 11)*
9. Categorization: coded pre-LLM neural plus two Other values. The elaborator loop is a training-data filter for a formal → formal task, so I coded neither fixed-pipeline-with-feedback nor neuro-symbolic; reconsider if you want neuro-symbolic to cover symbolic data filtering. *(—)*
