# python-file-io-csv-numpy

> 🌐 Русская версия: [README.md](./README.md)

- **Domain:** `programming`
- **Category:** `standard_script`
- **Section:** `scripts/python-file-io-csv-numpy/`
- **Format:** utility / script.

## Purpose & Workflow Impact
Practical guide and set of examples for reading and writing files of various formats (text, CSV, NumPy arrays) using standard Python libraries.

## Implementation Details
- Methods for working with text streams and file descriptors in Python via the built-in `open()` function specifying access modes ('r', 'w', 'a', '+', 'b')
- Utilization of the `with ... as` context manager for secure and automatic file closure
- Line-by-line reading and iteration over file objects using string methods `strip()`, `split()`, `read()`, `readlines()`, and `readline()`
- Processing of structured delimited text data using the standard `csv` module (`csv.reader`, `csv.writer`, `csv.DictReader`)
- Reading and writing of numerical arrays via the NumPy library using functions `np.savetxt()`, `np.loadtxt()`, and `np.genfromtxt()` with support for missing values (`nan`)
- NumPy array concatenation operations prior to saving using the `np.stack()` function

## Benefits
- Mastered basic data input-output algorithms in text and CSV formats with encoding control (UTF-8)
- Explored methods for aggregation and processing of tabular data using built-in iterators, `map()` functions, list comprehensions, and the `csv` module
- Demonstrated efficient loading of multidimensional numerical arrays from text files with capabilities for skipping rows (`skiprows`), selecting columns (`usecols`), and handling missing values
- Reviewed the limitations of standard reading methods and substantiated the rationale for utilizing specialized tools when working with mixed data types

## Summary
- The `with` context manager is the most reliable approach for file operations, guaranteeing closure even when exceptions occur.
- The `csv` module significantly simplifies the parsing of tabular files with comma or alternative delimiters compared to manual string parsing.
- NumPy library functions (`loadtxt`, `genfromtxt`) provide optimal capabilities for the rapid import of numerical matrices from text files.
- For comprehensive handling of heterogeneous tabular data containing both numerical and string columns, the use of specialized libraries (e.g., `pandas`) is recommended.
