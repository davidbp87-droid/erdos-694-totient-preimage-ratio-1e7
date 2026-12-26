# Erdős Problem #694 — totient-preimage ratio records to 10^7 (finite partial)

**Outcome class: PARTIAL (finite exact census). No complete solution, no
prize** (the problem has no prize; its asymptotic is prior work below).

For a totient value `n`, let `f_min(n)`/`f_max(n)` be the smallest/largest
`m` with `phi(m)=n`. Problem #694 asks to investigate
`max_{n<=x} f_max(n)/f_min(n)` over totient values `n`.
Statement: https://www.erdosproblems.com/694

## Prior work (declared; novelty check 2026-12-26)
- Carmichael asked whether some `n` has exactly one totient preimage
  (ratio 1); Erdős proved one such `n` would give infinitely many.
  Ford (1998) verified no Carmichael witness far beyond the range here, so
  the minimum-multiplicity statement below is **not** claimed as new.
- GPT-5.5 Pro (prompted by Price, 2026) proved the maximum ratio is
  `(e^gamma + o(1)) log log x`, with a Lean formalisation of the reduction
  conditional on Mertens' product theorem and Linnik's theorem.
  December 2026: an OpenAgentSwarms Lean result (accepted 2026-12-14)
  proves no Carmichael witness `0<n<=100`, citing Ford.
  erdosproblemaday (https://www.erdosproblemaday.com/problem/694):
  "NOBODY HAS SENT US AN ATTEMPT YET", no prize.
- OEIS (checked 2026-12-26, including Links/b-files): A002181 (least inverse
  totient, table to 10000 totient values), A006511 (largest inverse, b-file
  to 10000), A196079 (largest minus smallest, b-file to 10000), A057635.
  No OEIS sequence for the ratio `f_max/f_min` or its records was located.
  Zenodo/DataCite searches by problem number located no #694 deposit.
  This is a dated search, not a priority proof.

## New finite result
Exact `f_min`, `f_max`, preimage count and ratio records for every totient
value `n <= 10^7` (full output `results.txt`, records `data.csv`):

| x | max ratio | argmax n | f_min | f_max | totient values <= x |
|---|---|---|---|---|---|
| 100 | 4.329897 | 96 | 97 | 420 | 38 |
| 1000 | 4.731369 | 576 | 577 | 2730 | 291 |
| 10000 | 5.112616 | 7680 | 7681 | 39270 | 2374 |
| 100000 | 5.213459 | 63360 | 63361 | 330330 | 20254 |
| 1000000 | 5.539382 | 921600 | 921601 | 5105100 | 180184 |
| 10000000 | 5.847131 | 6635520 | 6635521 | 38798760 | 1634372 |

33 ratio records up to `10^7`; the last are `1658880: 5.836826`
(f_min 1661809, f_max 9699690), `4976640: 5.838627`, and
`6635520: 5.847131` (2639 preimages). There are 1,634,372 totient values
`<=10^7`; minimum preimage count in range is 2 (618,968 values attain it;
no Carmichael witness, cf. Ford above); maximum preimage count is 6311 at
`n=9676800`. `results.txt` gives the full multiplicity distribution and
top 64 ratios. Note `5.847131` is close to
`prod_{p<=19} p/(p-1) = 9699690/1658880 = 5.847...`, the bound below.

## Completeness bound (why the census is exact)
If `phi(m)=n<=10^7` and `m` has distinct prime factors `p_1<...<p_k`, then
`n >= prod (p_i-1) >= prod_{i<=k} (q_i-1)` for the `i`-th prime `q_i`.
For `k=9` this product is `36495360 > 10^7`, so `k<=8`, and
`m/n = prod p_i/(p_i-1) <= prod_{p<=19} p/(p-1) = 9699690/1658880`.
Hence every preimage satisfies `m <= floor(10^7 * 9699690/1658880) =
58471317`, and sieving `phi` to that bound finds all preimages.

## Method and verification
- `main.c`: exact integer arithmetic only; phi sieve to `58471317`,
  updating `f_min/f_max/count` for `n<=10^7`; ratio comparisons by exact
  cross-multiplication (`__int128`).
- `verify.py` (adversarial, independent): bound arithmetic re-derived;
  independent Python phi sieve for `n<=20000` reproducing all records
  there, the `x=10000` totient-value count, and small values
  (n=1: 1,2,2; n=2: 3,6,3; n=4: 5,12,4; n=6: 7,18,4; n=10: 11,22,2 as
  f_min,f_max,count); exact `phi(f_min)=phi(f_max)=n` by factorisation for
  every record and top-64 entry, ratios strictly increasing;
  multiplicity-distribution consistency; negative controls (mutated
  f_max, wrong f_min, non-increasing ratios) must be and are rejected.
- Reproduce: `./run.sh` (recompiles, recomputes under `nice -n 10`,
  recomputes `n<=20000`, runs `verify.py`). `SHA256SUMS` covers the files.

Signed: David Balsa <davidbp87@gmail.com>. Consent to publish/submit: yes.
Produced with Muse (Meta) Spark 1.3; David Balsa did not personally check
the computation. No peer review.
