# Proposal 142-a-map-smatrix-rank4-condensate, round 3

## Response to review-r2

The review-r2 verdict was ACCEPT WITH REQUIRED REVISIONS, with one required fix (finding 7). That fix is applied
exactly as specified. The final time-space clause of the payload now reads:

> Its time coordinate does not commute with the spatial coordinates on \(E_0\) and \(E_1\), and for noncommutativity
> between time and space the Bisognano--Wichmann step is not available beyond the Gaussian order, by the argument of
> Section~\ref{sec:status-B}~\cite{GomisMehen2000}.

The qualifier matches the scope of the cited argument (appH L615, "Beyond the Gaussian order the star product
enters"). It also removes the conflict with the Gaussian-order uses of the BW step and the modular flow in
sec:status-B (L591 and the 141 paragraph, L617-645). There is no other change to the text, the mathematics, the
claims or the scripts.

- **Diff r2 to r3.** `diff payload_src_r2.tex payload_src_r3.tex` shows the one changed line. The change inserts the
  text ` beyond the Gaussian order,` (27 bytes), so INS grows from 6653 to 6680 B.

## Result, Target and status, Target choice, Research and reasoning, Claim classification

Unchanged from r2; see `proposal-r2.md`. Two classification points:

- The consequence of the time-space noncommutativity is now **conditional** on the cited sec:status-B argument and
  is scoped beyond the Gaussian order.
- The time-space noncommutativity itself stays **established**.

Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change is proposed.

## Proposed changes

**File: `chapters/appH-microscopic-proofs.tex`, sec:status-A.**

- **Placement and anchor.** Unchanged from r2. The paragraph goes directly before
  `\paragraph{Missing step.}<CRLF>An error-controlled identification of the algebraic inclusion generated`. That
  anchor occurs once in the live file and is preceded by CRLF CRLF. It follows the paragraph "Scalarity dichotomy and
  noncentral condensate selection of the leaf bivector."
- **Exact bytes.** `payload-r3.tex` (CRLF, ASCII, 6680 B, 18 CRLF), from `payload_src_r3.tex`.
- **Text.** The r2 payload block with the single phrase above inserted.
- **Labels, cites, bib.** Unchanged from r2 (`GomisMehen2000` and `Chatzistavrakidis2011` are both VERIFIED). No
  new labels and no bib change.

## Verification

All files are in `proposals/142-a-map-smatrix-rank4-condensate/`. The r1 and r2 files are untouched.

**Hashes (sha256-16):**

| File | sha256-16 |
|---|---|
| `payload_src_r3.tex` | `97f255fd26f85f97` |
| `payload-r3.tex` | `cf0a16bf9828cbbb` |
| `mk_payload_142_r3.py` | `cce18d1829fdd891` |
| `mk_payload_142_r3.out` | `eb90711c56d57201` |
| `appH-spliced-r3.tex` | `2eea701754ef7ff7` |
| `cert_142_r3.out` | `92a81a83e47c461d` |

- **Script.** The mathematics script `s142_rank4_condensate.py` (`908cb88b51e2b673`) is unchanged. Its verified
  output is unchanged at 55/55. No mathematics was touched, so it was not re-run.
- **Generator.** `mk_payload_142_r3.py` is the r2 generator with only its file names changed to r3. The PRE pin
  stays at 1347f179.

**Reproduction pack** (run from the repo root):

```
python proposals/142-a-map-smatrix-rank4-condensate/mk_payload_142_r3.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/142-a-map-smatrix-rank4-condensate/appH-spliced-r3.tex --probe "A noncentral rank-4 stationary point of the matrix action" --probe "available beyond" --probe "Gaussian order, by the"
```

**Generator output:**

```
payload guards: CLEAN ; CTRL-FIRED x19 ; CTRL-status-surface FIRED
PRE   sha1 1347f17952b6606d387c38a0a94a903e03775eba  939360 B
INS   sha1 f745b79ac21bb3aa3d18b8585eba84b35e47cdb0  6680 B  CRLF=18
POST  sha1 3322fef563f10700472eb1b744383a8a743b02b5  946040 B
anchor PRE line 146, POST line 164 ; payload POST lines 146-163
join OK: predecessor = Scalarity dichotomy paragraph; successor = Missing step
```

**Compile certificate:**

```
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
probe 'A noncentral rank-4 stationary point of the matrix action': 1
probe 'available beyond': 1
probe 'Gaussian order, by the': 1
git diff --check rc=0 ; control FIRED
CERT PASS
```

**Notes on the certificate:**

- A first certificate run used the single probe "beyond the Gaussian order, by the argument". It found 0 matches
  (a PDF text-extraction line break) and reported CERT FAIL, although compilation was clean (rc all 0, 0 undefined,
  0 overfull). I re-ran it with the two shorter probes above. `cert_142_r3.out` holds the passing re-run.
- PRE was re-hashed live before generation and again after the certificate: 1347f179... / 939360 B, unchanged.
  Byte check: POST = 939360 + 6680 = 946040 B.

## Decisions Taken

- I took the required wording verbatim and made no other change.
- I replaced the failed long probe with two short probes that together cover the inserted phrase.

## Milestone assessment

Routine-plus, as in r2. This is not a breakthrough.

## Status-label recommendation

None. Problem A is unchanged at OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Author decision needed

None.

## Remaining open step

As in r2. The ranked avenues are:

1. the fluctuation operator about this background;
2. uniqueness of the Weyl pair;
3. invariant data at order Theta^2 and Theta^3;
4. selection of this background;
5. other algebras with C != 0.

## Special instructions for the gatekeeper

- Confirm that `diff payload_src_r2.tex payload_src_r3.tex` shows only the inserted phrase.
- Confirm INS f745b79a... and POST 3322fef5... against live PRE 1347f179....
- If appH moves before integration, the integrator re-anchors on the unique Problem A Missing-step anchor.
