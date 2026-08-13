# compare-url-lists

## 🇷🇺 Описание
Скрипт сравнивает два списка URL (или любых строк) из Excel/CSV и сохраняет результат в Excel:  
уникальные в первом файле, уникальные во втором и общие значения.

## 🇺🇸 Description
The script compares two URL lists (or any string lists) from Excel/CSV and saves an Excel report with:  
values unique to file 1, unique to file 2, and values present in both.

---

## 🚀 Features / Возможности
- Input formats: `.xlsx`, `.xls`, `.csv`
- Uses `URL`/`url` column when present, otherwise the first column
- Trims whitespace and ignores empty cells
- Sorted output for stable diffs
- Interactive mode or CLI arguments
- Timestamped output filename by default

---

## 🛠 Requirements / Требования
- Python 3.8+
- pandas
- openpyxl

---

## 📦 Installation / Установка
```bash
pip install -r requirements.txt
```

---

## ▶️ Usage / Запуск

### Interactive
```bash
python compare_url_lists.py
```

Then enter paths to two files.

### CLI
```bash
python compare_url_lists.py input_1.xlsx input_2.xlsx
```

Custom output path:
```bash
python compare_url_lists.py input_1.csv input_2.csv -o result.xlsx
```

---

## 📁 Output / Результат
Creates a file like:

`YYYY-MM-DD_HH-MM_compare_url_lists.xlsx`

**Sheets:**
- `Unique in File 1`
- `Unique in File 2`
- `In Both Files`

---

## 📄 Input tips / Подсказки по входу
Excel example (no header required):

| A |
|---|
| https://example.com/page-1 |
| https://example.com/page-2 |

CSV example with header:

```csv
URL
https://example.com/page-1
https://example.com/page-2
```

---

## 🧩 Notes / Примечания
- Comparison is exact string match (no URL normalization).
- Duplicates inside one file are ignored (set logic).
- Useful for sitemap vs index, crawl vs sitemap, Ahrefs vs GSC, and similar SEO list diffs.
