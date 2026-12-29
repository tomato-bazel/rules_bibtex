# Changelog

All notable changes to rules_bibtex. The format is loosely
[Keep a Changelog](https://keepachangelog.com/) — version headers
mirror the published bazel-registry entries.

## 0.0.6 — `arxiv` module extension

- `arxiv.fetch(id, sha256)` in `//bib:extensions.bzl` pins the source bundle of an arXiv paper. The repository offers `:source`, `:main_tex` and the tarball. Only `.tar.gz` bundles are unpacked.

## 0.0.5 — papers in `research_graph`

- `research_graph` takes `paper_asts`, Turtle files such as those of `latex_ast_to_rdf`, and merges them with the bibliography into one graph.

## 0.0.4 — `pin_check_suite` without `native.sh_binary`

- `pin_check_suite` creates only the runner per paper. The combined runner used `native.sh_binary`, which Bazel has removed.

## 0.0.3 — the bibliography is generated

- `cited_tex_paper` renders the `thebibliography` environment from its `bib_deps`, so no `bibliography.tex` has to be kept by hand.
- `pin_check` fetches the authoritative BibTeX.

## 0.0.2 — `cite_lint_test`

- New `cite_lint_test(name, srcs, bib_deps)`: fails when a `.tex` source cites a key that no entry defines.

## 0.0.1 — scaffold

- Initial scaffold via `rels scaffold`. No public API yet.
