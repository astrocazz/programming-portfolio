# reading-and-writing-files-csv-and-numpy

> 🌐 Русская версия: [README.md](./README.md)

- **Domain:** `programming`
- **Category:** `standard_script`
- **Section:** `scripts/reading-and-writing-files-csv-and-numpy/`
- **Status:** metadata and local paths sanitized; code and outputs preserved.

## Overview
Study methods for reading and writing text and CSV files in Python, as well as working with NumPy arrays using the savetxt, loadtxt, and genfromtxt functions.

## Core APIs & Techniques
- $$f(x) = a \cdot e^{b \cdot T} + c$$
- $$\mu = \frac{1}{N} \sum_{i=1}^{N} x_i$$
- $$\sigma = \sqrt{\frac{1}{N} \sum_{i=1}^{N} (x_i - \mu)^2}$$

## Implementation Details
- $x_{int} = \text{int.from.bytes}(bytes, byteorder='little', signed=False)$
- `data = \text{np.fromfile}(file, dtype=\text{np.uint16})`
- $$X_{norm} = \frac{X - X_{min}}{X_{max} - X_{min}}$$

## Key Outcomes
- The dependence of the CCD dark noise on temperature is non-linear and demonstrates noise reduction upon cooling.
- The optimal cooling mode for the investigated iDas 401 CCD is achieved at temperatures around -70 C.

## Numeric Data & Parameters
- t = [-30, -60, -65, -70, -75]
- noise = [186.662, 163.946, 153.506, 149.936, 148.511]

## Tools & Formats Reference
| Parameter | Value |
| - | - |
| CCD Dimension | 1024 x 128 |
| Data Format | uint16 / binary / CSV |
| Operating Temperature | -70 C |

## Metrics & Parameters
| Fit Model | Coefficients |
| - | - |
| Exponential | a \cdot e^{bT} + c |

## Observations
| Temperature, C | Noise Std, a.u. |
| - | -: |
| -30 | 186.66 |
| -60 | 163.95 |
| -65 | 153.51 |
| -70 | 149.94 |
| -75 | 148.51 |

## Sources & Notebooks
- [7_FileHandling_csv.ipynb](./sources/practice8/7_FileHandling_csv.ipynb)
- [practice8_3.py](./sources/practice8/CCD2008/practice8_3.py)
- [pracrice8_1.py](./sources/practice8/pracrice8_1.py)
- [pracrice8_2.py](./sources/practice8/pracrice8_2.py)
- [practice8.ipynb](./sources/practice8/practice8.ipynb)
- [practice8_3.py](./sources/practice8/practice8_3.py)

## Takeaways
- Algorithms for batch reading of text (CSV) and binary spectral data files using standard Python libraries and NumPy were developed.
- Processing of CCD array data (1024 pixels) was demonstrated, including the calculation of statistical characteristics (mean and standard deviation) and spectrum normalization.

## Environment & Notes
- Basic student familiarity with lists and loops in Python is assumed
- The environment file system allows creating and modifying text and CSV files
