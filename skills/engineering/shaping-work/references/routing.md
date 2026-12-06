# Routing by risk

Decide what to write from what could go wrong. Effort is not a trigger: a week of local
work behind a settled interface needs a brief and nothing else; one new column may need
a design.

## Triggers

Every row that applies adds its requirement. Project rules in `AGENTS.md` override this
table where they speak.

| If the change … | Write | And |
|---|---|---|
| is local, clear, reversible, one execution atom, and no other row applies | nothing: the request is the work item, at `risk: none` | deliver directly |
| has an unclear outcome, unclear users, or no checkable acceptance | brief, or PRD when there are several requirements or actors | do not design or build until the owner has decided the product questions |
| rests on a technical unknown that could change the approach | spike | record the result as a decision |
| adds a component or dependency, or leaves a design choice open across modules | design | a `D` row for any choice that outlives the feature |
| changes a contract someone else consumes (API, file format, schema, tool, CLI) | design | name the consumers, the compatibility rule, and the check that proves it |
| touches authentication, authorisation, privileges or a trust boundary | design | state the policy and the tests that must fail; independent review is required |
| changes persisted data or its schema | design | a plan when there is a backfill, a cutover, a cleanup or an irreversible step |
| spans repositories, services or stacks | design and plan | name who owns each side and how each is verified alone |
| destroys data, cannot be rolled back, or needs a coordinated rollout | design and plan | name the containment and the irreversible point; the owner approves it explicitly |
| is anything but the first row | plan, with one work package or more | publish work items |
| is a behaviour-preserving refactor | a brief stating what must not change | design only when a compatibility seam is involved |
| is an urgent fix for something broken in use | fix first, with a regression test | write up cause and follow-ups afterwards as work items |

Two cases that look alike and are not:

- **Unresolved product or design question inside a plan.** Do not turn it into a
  "discovery" work package to keep things moving. It blocks; take it back to the brief
  or the design.
- **A genuine unknown the owner has agreed to investigate.** That is a spike, with its
  own timebox and pass conditions.

## Record the route

In the brief or PRD, once:

```markdown
## Route

- Triggers: <the rows above that apply, or "none: local and reversible">
- Documents: <brief | prd> [, spike] [, design], plan
- Skipped: <anything the triggers called for that the owner chose not to do, and why>
```

Later documents link to it. When the route changes because something was learned,
change it here.

## New product, existing product

- **New product or repository.** There is no living layer yet. Set it up with
  `product-stewardship` first; the product PRD is then the first document, and the
  first features are shaped against it.
- **Existing product.** Read the living docs and the code the change touches before
  writing anything. Extend what exists: a new requirement to an existing area is a
  brief that cites the product PRD, not a second PRD beside it. State what must keep
  working.
