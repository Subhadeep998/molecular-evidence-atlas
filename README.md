# Molecular Evidence Atlas

**Graduate molecular biology, one claim and its evidence at a time.** Start with a yeast chromosome end. Follow it through DNA replication, gene expression and protein structure. Finish with a figure you can defend at journal club.

| Your route | Start here | Finish with |
|---|---|---|
| MSc · four study sessions | [Illustrated workbook](study/workbook.md) | Six solved concept breakers and an annotated structure |
| PhD · one journal club | [Worked paper and figure exercise](study/journal-club.md) | A figure audit with a competing explanation |
| Postdoc · one research discussion | [Evidence synthesis](study/journal-club.md#postdoctoral-synthesis) | A decision memo specifying what evidence would change your conclusion |

**[Read the paper desk](papers/README.md)** · **[Open the free tool practical](study/practical.md)**

### Why AlphaFold?

A predicted structure becomes more interesting when you ask which features you trust and which observation could change your mind. This independent teaching project takes inspiration from the [AlphaFold repository](https://github.com/google-deepmind/alphafold). All exercises use public records or supplied teaching data. A web browser is enough.

### Daily updates

GitHub Actions checks Europe PMC for recent open-access articles about budding yeast telomere biology. The desk displays up to 25 papers from the past 90 days, ordered by first publication date. This focused reading list accompanies the broader curriculum. A valid empty search is recorded. Network or data errors fail the run and preserve the previous published desk. The dated desk and Git history show the last successful check and earlier editions.

The primary trigger is **02:17 India time** (20:47 UTC the previous day). A second trigger at **04:43 India time** (23:13 UTC) retries if that local day's check is missing. GitHub may delay or drop scheduled jobs. Check the Actions history if the desk date is stale. For immediate recovery, open Actions → Paper desk → Run workflow on the default branch. Repository settings must allow Actions and the workflow's contents-write permission.

### Local use and publication

Requires Python 3.10+ with its standard library. From the repository root run:

```sh
python3 -m unittest discover -s tests -v
python3 scripts/refresh.py
```

To publish an extracted copy as a **new** public repository with an authenticated GitHub CLI, run the following inside the extracted folder. Use an account with permission to create repositories and push workflow files.

```sh
git init -b main
git add .
git commit -m "Launch Molecular Evidence Atlas"
gh repo create molecular-evidence-atlas --public --source=. --remote=origin --push
```

The initial push of the workflow starts the first refresh. Open the Actions tab to verify its result. All articles and database records link to their original publishers or repositories.
