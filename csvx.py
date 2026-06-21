# CSV Explorer
Filter, sort, describe, and export CSV files from the terminal.

## Usage
```bash
python csvx.py data.csv
python csvx.py data.csv --describe
python csvx.py data.csv --filter "age>30" --sort age
python csvx.py data.csv --filter "city~=london" --select name,age,city
python csvx.py data.csv --filter "score>=90" --out top_students.csv
```
