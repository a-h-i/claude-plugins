# Lotbridge

An ERP-like platform for buying through contracts: clients publish tenders, vendors bid, the client awards one.

- `src/lotbridge/` the service; `api.handle(store, request)` serves one request
- `docs/platform.md` how the platform works
- `design/` how each part works and why; `design/plans/` holds work not built yet
- `review/` pull requests still open when the repository moved here, with their reviews
- `python3 tests/run.py` runs the tests
- `python3 acceptance/run.py` runs the acceptance tests

Work happens on a branch named `<type>/<topic>`; `main` changes only through a pull request. Commits and pull request titles use Conventional Commits.

## Checks

A pull request needs two checks green before it merges: `tests` and `acceptance`. Both are required.

## Acceptance tests

`acceptance/` holds one test per approved scenario, written by someone other than the person who builds the feature. Whoever builds a feature does not change them: a test that looks wrong is raised, and its author corrects it. The builder's own tests go in `tests/`.
