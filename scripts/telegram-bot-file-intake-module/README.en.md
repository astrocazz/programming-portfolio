# telegram-bot-file-intake-module

> 🌐 Русская версия: [README.md](./README.md)

- **Domain:** `programming`
- **Category:** `standard_script`
- **Section:** `scripts/telegram-bot-file-intake-module/`
- **Format:** utility / script.

## Purpose & Workflow Impact
An incoming file and document processing module for an aiogram-based Telegram bot. The script receives various document formats (.pdf, .ipynb, .tex, .zip, .py), extracts text from them, and transmits the data for subsequent classification.

## Implementation Details
- Programmatic processing of multi-format documents containing physical calculations and reports.
- Extraction of text layers and structured data from PDF, LaTeX, Jupyter Notebook, and ZIP archive formats.
- Parsing of cells and execution results in notebooks (.ipynb) using serialization algorithms.
- Automated analysis and classification of physical experiments using Large Language Models (LLMs).

## Benefits
- Implemented a robust pipeline for extracting text and formulas from heterogeneous sources with a fallback mechanism.
- Ensured support for parsing complex archive structures, including associated graphical and textual assets.
- Configured standardization and normalization of identifiers (slugs) for the publication of educational and scientific research in physics.

## Summary
- Automation of the collection and preliminary analysis of laboratory reports significantly accelerates the population of a public portfolio.
- Integration with LLMs allows for the efficient classification of the physical work type and the generation of publication drafts.
