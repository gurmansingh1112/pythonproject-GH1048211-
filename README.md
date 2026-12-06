# Café Inventory Management System

## Purpose

This project is a Python-based inventory management system designed to help café owners and employees monitor stock levels, manage ingredients and process customer sales. It automatically calculates ingredient requirements and updates inventory based on product recipes whenever a sale is completed.

The dataset represents historical coffee shop sales, while recipes and inventory levels are simulated to support inventory management operations.

## Installation

- **Python version:** Python 3.13.3
- **Required library:** Pandas
- **Additional modules:** datetime and pathlib (included in Python)

Install Pandas using the following command:

```bash
pip install pandas
```

Download or clone this repository and ensure that all required CSV files are located in the same folder as the Python files.

## How to Run

Open a terminal in the project folder and execute:

```bash
python main.py
```

The application loads the required datasets and displays an interactive menu.

## Example Usage

The following menu is displayed when the application starts:

```text
================================
CAFE INVENTORY MANAGEMENT SYSTEM
================================
1. View product catalogue
2. View current inventory
3. View low-stock ingredients
4. View product recipe
5. Check product availability
6. Replenish stock
7. Process customer sale
8. View sales history
9. Exit
```

Example: Processing an order of five cappuccinos.

```text
Enter your choice: 7
Enter product ID: 40
Enter order quantity: 5
Sale completed successfully.
Total bill: $18.75
```

After processing this sale, the system automatically deducts:

- 90 g of espresso beans
- 600 ml of milk
- 5 small paper cups

The updated inventory is saved in `ingredients.csv`, and the transaction is recorded in `sales.csv`.

If sufficient stock is not available, the application rejects the sale without deducting ingredients.

## Key Features

- Product catalogue and recipe management.
- Inventory monitoring and low-stock identification.
- Ingredient availability checks before processing sales.
- Automatic ingredient requirement calculations.
- Stock replenishment and persistent inventory updates.
- Customer billing and sales processing.
- Automatic stock deduction after successful sales.
- Transaction recording and sales history.
- Exception handling for invalid inputs and file-related errors.
- Modular architecture using four interconnected Python classes.

## Files in This Repository

| File | What it does |
|---|---|
| `main.py` | Displays the interactive menu and connects the four classes. |
| `data_manager.py` | Loads CSV datasets, retrieves data and saves inventory updates. |
| `inventory.py` | Monitors stock levels, checks availability, deducts stock and handles replenishment. |
| `recipe.py` | Retrieves recipe details, calculates ingredient requirements and checks ingredient availability. |
| `transaction.py` | Calculates bills, processes sales and maintains sales records. |
| `products.csv` | Stores product IDs, categories, descriptions and selling prices. |
| `ingredients.csv` | Stores ingredient details, measurement units, current stock and minimum stock levels. |
| `recipes.csv` | Connects products with their required ingredients and quantities. |
| `historical_transactions.csv` | Contains historical sales records for the selected café location. |
| `sales.csv` | Stores new transactions processed through the application. |
| `README.md` | Provides project documentation and execution instructions. |

## Data

**Dataset:** Coffee Shop Sales — Maven Analytics

**Source:** https://mavenanalytics.io/data-playground/coffee-shop-sales

The original dataset contains historical transaction records from a fictional coffee shop operating across three locations in New York City. This project focuses on the Hell's Kitchen location.

The historical transaction records and product information are derived from the original dataset.

However, the original dataset does not contain detailed ingredient recipes or inventory records. Therefore, the following elements are based on simulated assumptions:

- Ingredient names and measurement units.
- Product-to-ingredient relationships.
- Ingredient quantities required for individual products.
- Initial inventory levels.
- Minimum stock thresholds.

The historical transactions are stored separately from new sales generated through the application.

## Future Improvements

The project can be extended to support data-driven inventory management through:

- Demand forecasting using historical sales data.
- Automated stock replenishment recommendations.
- Ingredient consumption and wastage analysis.
- Migration from CSV-based storage to a relational database.

## Author

Gurman Singh
Student_ID - GH1048211

BSc Data Science, AI & Digital Business

GISMA University of Applied Sciences
