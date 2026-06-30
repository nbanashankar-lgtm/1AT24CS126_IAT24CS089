# Restaurant Billing System (Java Swing + JDBC)

A complete, robust desktop restaurant billing application built for the VTU **Restaurant Billing System** mini-project. Displays the menu, takes orders, calculates the bill with GST (CGST + SGST), saves orders to a MySQL database (with offline fallback simulation), and generates a printable receipt.

---

## 1. Why Button Click Events Fail & How We Fixed Them

When buttons like **Add to Order**, **Remove Selected**, **Generate Bill**, or **New Order** do nothing when clicked in Java Swing, it is almost always caused by one of these issues:

### Pitfall 1: Missing or Incorrect `ActionListener` Registration
If you create a button `JButton addBtn = new JButton("Add to Order");` but forget `addBtn.addActionListener(...)`, clicking the button produces no event or function call.
* **Our Fix**: In `RestaurantBillingApp.java`, every button explicitly registers an action listener (via Java 8 lambdas or anonymous classes):
  ```java
  addButton.addActionListener(e -> handleAddToOrder());
  removeButton.addActionListener(e -> handleRemoveSelected());
  newOrderButton.addActionListener(e -> handleNewOrder());
  generateButton.addActionListener(e -> handleGenerateBill());
  ```

### Pitfall 2: Silently Swallowed Exceptions (`NumberFormatException` / `NullPointerException`)
If a user leaves the quantity field blank or enters letters, `Integer.parseInt(quantityField.getText())` throws a `NumberFormatException`. If unhandled or caught silently, the event thread aborts without updating the UI.
* **Our Fix**: Each handler wraps user inputs in explicit `try-catch` blocks and pops up user-friendly `JOptionPane` alerts instead of failing silently.

### Pitfall 3: Table & Total Refresh Disconnect
Modifying the internal data structure (`Order`) does not automatically refresh the Swing `JTable` visual model.
* **Our Fix**: Every button action finishes by calling `refreshTableAndTotals()`, which clears `DefaultTableModel` rows, repopulates current line items, and updates the formatted currency labels.

---

## 2. Project Structure

```
Restaurant Billing System/
├── schema.sql                  -> MySQL database setup & 10 sample menu items
├── README.md                   -> Project documentation & setup guide
└── src/
    ├── MenuItem.java            -> Abstract base class (Encapsulation)
    ├── FoodItem.java            -> Subclass (Inheritance)
    ├── BeverageItem.java        -> Subclass (Inheritance)
    ├── OrderItem.java           -> Line item (Menu item + quantity + price)
    ├── Order.java               -> Order management + bill & 5% GST calculations
    ├── InvalidQuantityException.java -> Custom checked exception
    ├── DatabaseManager.java     -> JDBC operations + graceful offline fallback
    ├── Receipt.java             -> Receipt text formatter & file saving
    └── RestaurantBillingApp.java-> Main Swing GUI application
```

---

## 3. Setup & Running Instructions

### Step 1: Database Setup (MySQL)
Open MySQL Workbench or MySQL Command Line and execute `schema.sql`:
```sql
SOURCE schema.sql;
```
*(Note: If MySQL is offline during lab evaluation or testing, `DatabaseManager` automatically activates **Offline Fallback Mode** so the UI and all buttons continue to work seamlessly!)*

### Step 2: Compile & Run via Command Line / IDE
If using IntelliJ IDEA, Eclipse, or NetBeans, open this folder as a Java project and run `RestaurantBillingApp.java`.

From command line:
```bash
# Compile all classes into bin directory
javac -d bin src/*.java

# Run application
java -cp bin RestaurantBillingApp
```
*(If connecting to MySQL via CLI, append the MySQL Connector JAR to your `-cp` classpath).*
