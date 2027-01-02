# Skills companion · Reproducibility exercise

**A procedure is useful to read but should require an explicit invocation. How should it be presented?**

Use the [2 January 2027 source snapshot](https://github.com/Albertito-AI/mattpocock-skills-atlas/tree/5d7b6c3c615718e050bd9afe371d94e255b73326). Write down your decision and the passage or value on which it depends before opening the guide.

<details>
<summary>Review the reasoning</summary>

Compare its stated trigger and actual invocation rule. Test a matching request and a related request that should leave it inactive.

**Boundary of the conclusion**
Reading a procedure confers no additional permissions.

</details>

## Find the evidence

- [README.md](https://github.com/Albertito-AI/mattpocock-skills-atlas/blob/5d7b6c3c615718e050bd9afe371d94e255b73326/README.md)
- [GLOSSARY.md](https://github.com/Albertito-AI/mattpocock-skills-atlas/blob/5d7b6c3c615718e050bd9afe371d94e255b73326/GLOSSARY.md)
- [SCOPE.md](https://github.com/Albertito-AI/mattpocock-skills-atlas/blob/5d7b6c3c615718e050bd9afe371d94e255b73326/SCOPE.md)
- [CONTRIBUTING.md](https://github.com/Albertito-AI/mattpocock-skills-atlas/blob/5d7b6c3c615718e050bd9afe371d94e255b73326/CONTRIBUTING.md)
- [.agents/invocation.md](https://github.com/Albertito-AI/mattpocock-skills-atlas/blob/5d7b6c3c615718e050bd9afe371d94e255b73326/.agents/invocation.md)

## Compare the workflow

Compare the decision above with the upstream project at a recorded revision.

Use [mattpocock/skills (upstream)](https://github.com/mattpocock/skills) as the reference point. Keep inputs and scoring criteria fixed. Record errors before comparing elapsed times.

- **Measure** Correct decisions, number of manual lookups and time until the supporting record is found.
- **Scope** Compare the shared task only. A fork may add a companion that upstream does not supply.

This is a comparison design. It makes no claim of superiority.

## Check a local copy

The following command checks the selected bytes at the linked revision from the repository root using GNU coreutils. It reads local files only. If a file differs, check the revision and line endings before relying on it. A later revision may legitimately differ.

```sh
sha256sum --check <<'DIGESTS'
345041d56cf1411b6b3ca1cc54014d26c563890f817f4cb9e2cb193dcd771a3e  README.md
4b5291aae26ee0cca5ee31c20b4652d3988a063b2348ed48a751ce9c660a5614  GLOSSARY.md
4d5c09ef33193d9db3dac2e6e11e5d6b1abcfe08135d20c8a6d9cd3b0d6ed866  SCOPE.md
4d0051793d0c73d0ae5f892cad1dc32030d839c4cd31b0496985f18b44cebfcf  CONTRIBUTING.md
a8ee3ff9cab8fe247c5de4312320117c001df548960970a2769856349ec09402  .agents/invocation.md
DIGESTS
```

These digests check the selected files. They cannot establish the correctness of a decision. Keep your source revision, evidence, decision and any unresolved issue together.
