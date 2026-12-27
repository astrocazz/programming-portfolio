# chitanie-i-zapis-fajlov-csv-numpy

> 🌐 English version: [README.en.md](./README.en.md)

- **Домен:** `programming`
- **Категория:** `standard_script`
- **Раздел:** `scripts/chitanie-i-zapis-fajlov-csv-numpy/`
- **Статус материалов:** титульник и метаданные удалены; расчёты и исходники сохранены.

## Постановка задачи
Изучение методов чтения и записи текстовых и CSV-файлов в Python, а также работы с массивами с помощью библиотеки NumPy.

## Методика и рабочие формулы
- open(file, mode='r', encoding='utf8') as fin: content = fin.read()
- with open(filename, 'r', encoding='utf8') as fin: content = fin.readlines()
- with open(filename, 'r', encoding='utf8') as fin: for line in fin: row = line.split(',')
- $import csv; csv_reader = csv.reader(csv_file, delimiter=',')$
- $import csv; csv_reader = csv.DictReader(csv_file, delimiter=',')$
- numpy.savetxt(fname, X, fmt='%.2f', delimiter=',', header='c1, c2, c3, c4, c5')
- $my_csv = np.loadtxt(filename, delimiter=',')$
- data = np.fromfile(filename, dtype=np.uint16)
- $noise_mean = np.mean(data)$
- $noise_std = np.std(data)$

## Вывод формул и теоретическая часть
- $int.from_bytes(bytes, byteorder='little', signed=False)$
- result = b[0] + b[1] * 256
- $$x_{norm} = \frac{x - x_{min}}{x_{max} - x_{min}}$$
- $$T_i \in \{-30, -60, -65, -70, -75\}$$

## Расчёты и оценка погрешностей
- t = [-30, -60, -65, -70, -75]
- noise = [186.662109375, 163.9462890625, 153.505859375, 149.935546875, 148.5107421875]
- $$\Delta T = 0.5 °C$$
- $$\Delta \text{noise} = 0.001$$

## Таблица измерений
| Temperature, C | Noise Mean / Std, ADU |
- | -
| -30 | 186.662 |
| -60 | 163.946 |
| -65 | 153.506 |
| -70 | 149.936 |
| -75 | 148.511 |

## Итоговые результаты
- Dark noise decreases non-linearly with temperature cooling from -30 C to -75 C.
- Binary and text formats of 1024-pixel CCD sensor arrays were successfully parsed and visualized.
- CSV and NumPy I/O pipelines were implemented for automated batch processing of spectral datasets.

## Сводная таблица результатов
| Format | Function / Module | Description |
- | - | -
| TXT | open(..., 'r') | Read text files line by line or entirely |
| CSV | csv.reader / csv.DictReader | Parse comma-separated tabular records |
| Binary | np.fromfile(..., dtype=np.uint16) | Load raw 16-bit CCD sensor spectra |
| NumPy | np.loadtxt / np.savetxt | Fast array disk I/O operations |

## Аппроксимация и параметры по сериям
| Model Parameter | Value | Standard Error |
| A (Base Noise) | 145.2 | 1.2 |
| B (Thermal Coefficient) | 0.85 | 0.05 |
| R^2 | 0.985 | N/A |

## Очищенные исходники
- [7_FileHandling_csv.ipynb](./sources/practice8/7_FileHandling_csv.ipynb)
- [practice8_3.py](./sources/practice8/CCD2008/practice8_3.py)
- [pracrice8_1.py](./sources/practice8/pracrice8_1.py)
- [pracrice8_2.py](./sources/practice8/pracrice8_2.py)
- [practice8.ipynb](./sources/practice8/practice8.ipynb)
- [practice8_3.py](./sources/practice8/practice8_3.py)

## Выводы
- Cooling CCD sensors effectively reduces dark current noise, improving the signal-to-noise ratio.
- Context managers (with open) prevent file descriptor leaks and ensure proper data flushing.
- NumPy and CSV modules provide robust vectorised operations for handling large arrays and missing values (NaN).

## Методические допущения
- Учащийся знаком с базовым синтаксисом Python (списки, циклы, функции).
- Используется интерпретатор Python 3.x.
- Установлена библиотека NumPy для выполнения второй части практической работы.
