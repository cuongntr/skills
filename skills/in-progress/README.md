# In progress

Skills being built before they are promoted. They are public in the repository, but not in the plugin, not covered by the changelog, and hidden from the `npx skills` installer. Expect them to change without notice.

Every skill here sets this in its frontmatter, which hides it from `npx skills` unless `INSTALL_INTERNAL_SKILLS=1` is set (`scripts/check_skills.py` enforces it):

```yaml
metadata:
  internal: true
```

To promote a skill, first show that it changes what an agent does compared with no skill at all ("Show that a change matters" in [CLAUDE.md](../../CLAUDE.md)). Then move its folder to a shipped bucket, remove the `metadata.internal` flag, and list it in `.claude-plugin/plugin.json`, `README.md`, the bucket README and the changelog.

This bucket is currently empty.
