# Proposed run-cycle.md addition: visual-bridge in the loop (author to paste; .claude/ is author-edit-only)

Insert after the "Pathfinder and adversary in the loop" paragraph of `.claude/commands/run-cycle.md`:

**Visual bridge in the loop (author directive, 2026-12-26).** The advisory agent `visual-bridge` (definition in
`.claude/agents/visual-bridge.md`) links the lab to the remote vision-only swarm at `C:\Users\redgi\Projects\visual\`,
using files only. It has the same containment as the other advisory agents:
- it is not counted toward `--items` or `--rounds`;
- it is skipped first under rate or budget pressure;
- it never edits `chapters/`, `bib/` or `proposals/`;
- it never changes or requests a label change.

Its dispatches:
- **Kickoff (mode K):**
  - Run it at run start, and whenever an integration batch is committed by the author.
  - The orchestrator first builds the current PDF out of repo, never touching the tracked PDF. It passes the path;
    the bridge copies it to `visual/incoming/namcg-book7-<date>.pdf`.
- **Mail round (mode M):**
  - Run it after every integration and at every milestone verdict, if `swarm/mail/outbox/` has new replies.
  - It validates them against the board PNGs and the manuscript, and writes atomic challenges or instructions to the
    swarm inbox.
- **Route (mode R):**
  - Run it after a mail round that yields survivors.
  - Its `reports/visual/route-<ts>.md` lists figure candidates and visually suggested routes.
  - **Figure candidates** become ordinary researcher proposals. The figure asset goes under `figs/` with provenance;
    the gatekeeper checks every claim the figure and caption make; the integrator places it. Each must first pass
    mode V print validation (>= 3840 px long side).
  - **Visually suggested routes** go to the researcher as leads for the named closing step. Proposals for core
    changes go to `fundamentality` as `STRUCTURAL - author only`.
  - A visual verdict is a conjecture with a rendered check. It never counts as a derivation, closes nothing, and
    changes no label.

Save every bridge reply verbatim as `reports/visual/bridge-<mode>-<YYYYMMDD-HHMM>.md`.

## Install (author)

```
! cp reports/visual/visual-bridge.agent.md .claude/agents/visual-bridge.md
```

Then paste the paragraph above into `.claude/commands/run-cycle.md`. The new agent type becomes dispatchable from the
next session start. Until then the orchestrator runs the bridge's duties directly, with the same rules.
