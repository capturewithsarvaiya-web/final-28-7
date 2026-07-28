# Inventory List Analyzer

A simple command-line Python program to record inventory items and generate a
summary report — totals, averages, most/least stocked items, categories,
search, and sorted listings.

## Features

- **Add items interactively** — enter item name, category, and quantity in a
  loop; keep adding as many items as you like.
- **Inventory summary**
  - Total number of items
  - Total quantity across all items
  - Average quantity
  - Highest and lowest quantity
- **Most / Least stocked item(s)** — lists every item matching the max/min
  quantity (ties included).
- **Unique categories** — set of all distinct categories entered.
- **Search item** — search by (partial, case-insensitive) name and print
  matching item details.
- **Sorted item list** — all items sorted by quantity, highest to lowest.
- **Alphabetical category list** — categories sorted A–Z.

## Requirements

- Python 3.x (no external libraries needed)

## How to Run

```bash
python "final 28-7.py"
```

## Usage Walkthrough

1. The program prints a welcome banner.
2. You're prompted to enter details for each item:
   - Item Name
   - Category
   - Quantity
3. After each item, you're asked `Add More Items? (y/n)`.
   - Enter `y` to add another item.
   - Enter anything else to stop and generate the summary.
4. The program then prints:
   - Inventory Summary (totals, average, highest/lowest quantity)
   - Most Stocked Item(s)
   - Least Stocked Item(s)
   - Unique Categories
   - A prompt to search for an item by name
   - Items sorted by quantity (descending)
   - Categories in alphabetical order
   - A closing "Thank You" message

## Example Session

```
**********************************
WELCOME TO INVENTORY LIST ANALYZER
**********************************

Enter Item Name : milk
Enter Category : dairy
Enter Quantity : 10
Add More Items? (y/n) : y

Enter Item Name : choco
Enter Category : milky
Enter Quantity : 30
Add More Items? (y/n) : y

Enter Item Name : ice cream
Enter Category : amul
Enter Quantity : 60
Add More Items? (y/n) : n

*******************************
******* INVENTORY SUMMARY *****
*******************************

Total Items : 3
Total Quantity : 100
Average Quantity : 33.333333333333336
Highest Quantity : 60
Lowest Quantity : 10

Most Stocked Item
ice cream - 60

Least Stocked Item
milk - 10

Unique Categories
milky
dairy
amul

Search Item
Enter Item Name : ice cream
Item Found
Name : ice cream
Category : amul
Quantity : 60

Items Sorted By Quantity

ice cream - 60
choco - 30
milk - 10

Categories in Alphabetical Order
amul
dairy
milky

Thank You
```

## Notes / Known Limitations

- Item names and categories are stored in lowercase (leading/trailing spaces
  trimmed) regardless of how they're typed.
- Quantity input assumes a valid integer is entered — non-numeric input will
  cause an error (no input validation is currently implemented).
- Sorting is done with a simple manual bubble/selection-style loop rather
  than Python's built-in `sort()`, purely for the item list; category
  sorting does use `list.sort()`.
- The "Add More Items?" check only continues the loop when the answer is
  exactly `y`; any other input (including `Y`, `yes`, etc.) ends data entry.

## File

- `final 28-7.py` — main script containing all program logic.
