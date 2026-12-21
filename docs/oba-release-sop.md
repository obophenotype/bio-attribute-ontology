Release Workflow for the Ontology of Biological Attributes (OBA)
================================================================


See the OBA-specific [ODK release workflow document.](odk-workflows/ReleaseWorkflow.md)

OBA differs from it in one place: `src/ontology/reports/release-diff.md` (the diff against the previous release, made by `make prepare_release`) is not committed. Create the GitHub release with `sh run.sh make public_release` in `src/ontology`, after the release PR is merged and in the same checkout where `prepare_release` ran. It creates a draft release with the release files and `release-diff.md` attached; check it and publish it on GitHub.

`run.sh` passes your GitHub token (`GH_TOKEN`) into the container. The tag is `v` plus today's date, so if you run it on a later day than the release, pass the release date: `sh run.sh make public_release VERSION=YYYY-MM-DD`.
