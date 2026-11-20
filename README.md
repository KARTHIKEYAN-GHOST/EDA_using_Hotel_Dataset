# Exploratory Data Analysis of Hotel Sales Data

This project performs basic exploratory data analysis on two hotel transaction CSV files. The script combines the files and calculates invoice-level and item-level summaries to inspect sales activity.

## Files

- `i1.csv`
- `i2.csv`
- `EDA_Hotel_Dataset.py`

Both CSV files contain transaction fields such as date, timestamp, invoice number, item name, price, quantity, subtotal, discount, tax, final total, table number, server name, covers, variation, category, and HSN.

## Analysis performed

The script:

1. Loads both CSV files with pandas.
2. Combines them using an outer merge.
3. Prints dataframe information, descriptive statistics, and shape.
4. Counts missing values.
5. Displays unique invoice numbers and the number of unique invoices.
6. Calculates the sum of `Final Total` and an average per unique invoice.
7. Looks up a selected invoice total.
8. Calculates total quantity sold by item and plots the top three items.
9. Calculates sales totals grouped by item.
10. Includes date/invoice-oriented and above-average invoice calculations.

## Technology

- Python
- pandas
- Matplotlib

## Run locally

```bash
git clone https://github.com/KARTHIKEYAN-GHOST/EDA_using_Hotel_Dataset.git
cd EDA_using_Hotel_Dataset

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install pandas matplotlib
```

The script currently reads `/content/i1.csv` and `/content/i2.csv`, which are Google Colab paths. For local execution, change those lines to:

```python
df1 = pd.read_csv("i1.csv")
df2 = pd.read_csv("i2.csv")
```

Then run:

```bash
python EDA_Hotel_Dataset.py
```

## Output

The script prints summary statistics and grouped sales information, and displays a bar chart of the three items with the highest total quantity.

## Notes

The two files are combined with an outer merge using pandas' default common-column behavior. Confirm that this is the intended operation for the source data: if the files are separate batches of the same transaction schema, `pd.concat` may be more appropriate than a relational merge. Some later calculations use fixed invoice/date values, so those lines may need to be adapted when the input files change.
