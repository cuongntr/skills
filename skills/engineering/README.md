# Engineering

Skills for building and steering a software product. Shipped in the plugin.

## The three loops

Three skills that work as one system, at three time scales. Install the three together: each hands work to the others by name. They carry copies of files kept in `shared/`: all three carry `conventions.md`; `shaping-work` and `delivering-work` carry `trackers.md` and `scripts/work_items.py`; `product-stewardship` and `delivering-work` carry `closing.md`, the steps for folding a feature back into the living docs.

```text
product-stewardship ── living docs ──▶ shaping-work ── work items ──▶ delivering-work
        ▲                                                                   │
        └──────────────── fold the finished feature back ──────────────────┘
```

- **[product-stewardship](./product-stewardship/SKILL.md)**: Keep the product's living layer true and small (product PRD, glossary, architecture, invariants, decisions, roadmap, `AGENTS.md`) and run direction reviews. Weeks.
- **[shaping-work](./shaping-work/SKILL.md)**: Route a request by risk, write only the documents that risk calls for, get them independently reviewed, publish work items to any tracker. Days.
- **[delivering-work](./delivering-work/SKILL.md)**: Take one work item from ready to done with evidence, verify in proportion to risk, fold the finished feature back into the living docs. Hours.

## Audits

- **[architecture-premise-audit](./architecture-premise-audit/SKILL.md)**: Test whether a project is built around the right system archetype, deriving expected capabilities before trusting the repository's vocabulary. Only on an explicit request for a broad premise audit.
