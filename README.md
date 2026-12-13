 Week 03

AI Tool Used:Gemini
Prompt Used:"His week you will combine everything you have learned so far: input, type conversion, f-strings, loops, and this week's new topic conditions.
What did you change? : I adjusted the base prices to 250 TRY for weekdays and 300 TRY for weekends, and added `.lower()` to input strings to handle case-insensitivity.

 Tests:

1.Input: Name: Zeynep | Age: 22 | Day: weekday | Student: yes
Result:`Zeynep: 175.00 TRY (Student)`
2.Input: Name: Ali | Age: 5 (Boundary Age) | Day: weekend | Student: no
Result:`Ali: 0.00 TRY (Free)`
3.Input: Name: Ahmet | Age: 130
Result:`Invalid age.`
4.Input: Name: Ayşe | Age: 70 | Day: weekday | Student: no
Result:`Ayşe: 125.00 TRY (Senior)`
5.Input: Name: Mehmet | Age: 10 | Day: weekend | Student: no
Result:`Mehmet: 180.00 TRY (Child)`
6.Input: Name: Elif | Age: 30 | Day: weekday | Student: no
Result:`Elif: 250.00 TRY (Standard)`
7.nput: Name: Can | Age: 20 | Day: holiday | Student: yes
Result:`Invalid day.`
8.Input: Name: Deniz | Age: 20 | Day: weekday | Student: maybe
Result:`Please answer yes or no.`
9.Input: Name: Ece | Age: 5 (Boundary Age) | Day: weekday | Student: yes
Result:`Ece: 0.00 TRY (Free)`
10.Input: `q`
Result: Program ends and displays the ticket summary.











WEEK 04:
# Campus Cafe Order Automation ☕

A robust Python console application developed for managing a campus cafe's ordering process, calculating discounts, handling validation safely, and generating daily cash register reports.

## Repository & Course Info
- **Repository Name:** `mis203-basic-programming`
- **Script File:** `campus_cafe.py`
- **Course:** Management Information Systems (MIS) Python Laboratory

## Features

- **Interactive Order Management:** Allows entering customer names, selecting products, and processing orders dynamically using a `while` loop.
- **Robust Input Validation:** Prevents crashes from empty names or invalid product choices using conditional statements and flow control (`continue`).
- **Student Discount Policy:** Automatically applies a 25% discount for students.
- **Built-in Python Libraries:**
  - `random`: Integrates a 10% chance for a lucky surprise 50% discount draw.
  - `math`: Rounds up final pricing neatly using `math.ceil()`.
- **Daily Executive Report:** Tracks total items sold, lucky draw winners, and total revenue upon quitting (`q`).

## Menu & Pricing

| Product ID | Product Name | Base Price (TL) |
| :---: | :--- | :---: |
| **1** | Coffee | 80 TL |
| **2** | Sandwich | 120 TL |
| **3** | Dessert | 90 TL |

## Week 04 Assignment Submission Details

- **AI Tool Used:** None
- **Prompt Used:** Create a Python console script for a campus cafe order system using a `while` loop, conditionals (`if-elif-else`), `input()`, `print()`, and at least two built-in libraries (`random` and `math`) without using advanced functions (`def`).
- **What did you change?** Added robust input validation (`.strip()`, `.lower()`, and empty string checks) to prevent the program from crashing on unexpected user entries. Integrated `random` for a surprise discount draw and `math.ceil()` for clean price rounding.
- **What does break do in your program?** The `break` statement immediately terminates the `while` loop when the user types `'q'`, exiting the ordering process and safely triggering the final daily revenue report.

## How to Run

1. Make sure you have Python installed on your machine.
2. Clone the repository `mis203-basic-programming` or download the `campus_cafe.py` file.
3. Open your terminal or command prompt and run the script:
   ```bash
   python campus_cafe.py






























  WEEK 08 :

* **AI Tool Used:** Gemini
* **Prompt Used:** Campus Cafe Order Desk assignment specification (three Python files: `main.py`, `cafe.py`, `storage.py`, plus `data/menu.txt`, order validation, file persistence, history, and sales report).
* **What did you change?** Kept the implementation strictly aligned with introductory Python structures and verified that invalid menu lines, missing files, invalid quantities, and order cancellations are handled cleanly without crashes.
* **Tests:**
  1. **Discount boundary (300 TRY):** Ordered items totaling `300.00 TRY` -> applied `10%` (`30.00 TRY`) discount for a final total of `270.00 TRY`; tested a `299.00 TRY` subtotal -> applied `0.00 TRY` discount.
  2. **Invalid menu line and missing `menu.txt`:** Added `Z99|Juice|drink|10|5` to `data/menu.txt` -> printed `Skipped line ...` and skipped it; temporarily renamed `data/menu.txt` -> printed `data/menu.txt not found. Create it first.` and exited cleanly.
  3. **Two consecutive runs & empty order:** Created orders in run 1, exited with `quit`, and ran `python3 main.py` again -> `history` and `report` included prior orders and `menu` showed updated stock; entering `done` with no items printed `Order cancelled (no items).` without saving.
* **Why three files?** `cafe.py` defines the domain classes (`MenuItem` and `Order`) and business rules like stock deduction and discounts, `storage.py` handles file paths and reading/writing `data/` text files, and `main.py` manages the CLI loop and user prompts. Splitting responsibilities into three focused files makes each part easier to read, test, and maintain than one long script.







