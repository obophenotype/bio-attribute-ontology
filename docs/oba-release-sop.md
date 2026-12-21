Release Workflow for the Ontology of Biological Attributes (OBA)
================================================================


See the OBA-specific [ODK release workflow document.](odk-workflows/ReleaseWorkflow.md)

OBA differs from it in one place: `src/ontology/reports/release-diff.md` (the diff against the previous release, made by `make prepare_release`) is not committed. It is ignored by git and attached to the GitHub release as an asset, together with the release files:

```
gh release create vYYYY-MM-DD --repo obophenotype/bio-attribute-ontology --target master --title 'YYYY-MM-DD Release' --generate-notes \
  oba.owl oba.obo oba.json oba-base.owl oba-base.obo oba-base.json \
  oba-basic.owl oba-basic.obo oba-basic.json oba-full.owl oba-full.obo oba-full.json \
  src/ontology/reports/release-diff.md
```
