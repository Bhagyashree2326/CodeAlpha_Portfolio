# 📈 Stock Portfolio Tracker

## Description
The Stock Portfolio Tracker is a simple Python program developed as part of the CodeAlpha Python Programming Internship. It allows users to enter stock names and quantities, calculates the investment for each stock using predefined stock prices, displays the total investment value, and optionally saves the result to a text file.

## Features
- Displays available stocks and their prices.
- Accepts stock names and quantities from the user.
- Calculates investment for each selected stock.
- Calculates the total investment value.
- Saves the total investment value to a text file (`portfolio.txt`) if the user chooses.

## Technologies Used
- Python 3

## Concepts Used
- Dictionary
- Input/Output
- Basic Arithmetic
- Loops
- Conditional Statements
- File Handling (Optional)

## Project Structure
```
CodeAlpha_Portfolio/
│── Portfolio.py
│── README.md
│── portfolio.txt (Generated when the user saves the result)
```

## How to Run
1. Install Python 3 on your computer.
2. Download or clone this repository.
3. Open the project in VS Code.
4. Run the program:
   ```
   python Portfolio.py
   ```
5. Enter:
   - Number of different stocks.
   - Stock name.
   - Quantity.
6. View the total investment value.
7. Choose **yes** to save the result in `portfolio.txt` or **no** to exit.

## Sample Output

```
===== STOCK PORTFOLIO TRACKER =====
Available Stocks:
AAPL : ₹1800
TCS : ₹2500
GOOG : ₹1500
MSFT : ₹3200
AMZN : ₹1400

Enter the number of different stocks you want to buy: 2

Enter Stock Name: AAPL
Enter Quantity: 2
Investment in AAPL: ₹3600

Enter Stock Name: TCS
Enter Quantity: 1
Investment in TCS: ₹2500

==================================
Total Investment Value = ₹6100
==================================

Do you want to save the result? (yes/no): yes

Report saved successfully in portfolio.txt
```

## Future Enhancements
- Read stock prices from a CSV file.
- Add more stocks.
- Display profit/loss.
- Build a graphical user interface (GUI).

## Internship
This project was developed as part of the **CodeAlpha Python Programming Internship**.