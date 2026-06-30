# VTU MINI-PROJECT REPORT & SYNOPSIS
## Restaurant Billing System (Java Swing + JDBC + MySQL)

---

### 1. Abstract
The **Restaurant Billing System** is a standalone desktop application developed using **Java Swing** for the Graphical User Interface (GUI) and **JDBC (Java Database Connectivity)** for backend persistence with **MySQL**. The system automates order management, item selection, tax calculation (CGST + SGST), and receipt generation. Built strictly upon Object-Oriented Programming (OOP) principles, the software demonstrates encapsulation, inheritance, exception handling, and modular architecture suitable for Visvesvaraya Technological University (VTU) mini-project evaluation.

---

### 2. Objectives
1. **Automate Billing Operations**: Eliminate manual calculation errors by dynamically computing item totals, 2.5% CGST, 2.5% SGST, and Grand Total.
2. **Object-Oriented Design**: Utilize abstract classes, subclasses, custom exceptions, and encapsulated data models.
3. **Database Persistence**: Store all processed orders and line items permanently in MySQL relational tables.
4. **Resilience & Offline Fallback**: Ensure application availability even when database servers are disconnected.
5. **Printable Receipt Generation**: Format and save text-based receipts automatically upon order finalization.

---

### 3. System Architecture & OOP Class Diagram

The application uses a layered architecture separating GUI components, domain data models, and database managers.

```mermaid
classDiagram
    class MenuItem {
        <<Abstract>>
        -int id
        -String name
        -double price
        +getId() int
        +getName() String
        +getPrice() double
        +getCategory()* String
    }

    class FoodItem {
        +FoodItem(id, name, price)
        +getCategory() String
    }

    class BeverageItem {
        +BeverageItem(id, name, price)
        +getCategory() String
    }

    class OrderItem {
        -MenuItem menuItem
        -int quantity
        +OrderItem(menuItem, quantity)
        +getTotalPrice() double
    }

    class Order {
        -String customerName
        -List~OrderItem~ items
        +addItem(item, qty)
        +removeItem(index)
        +getSubtotal() double
        +getCGST() double
        +getSGST() double
        +getGrandTotal() double
    }

    class InvalidQuantityException {
        <<Exception>>
        +InvalidQuantityException(message)
    }

    class DatabaseManager {
        <<Static Utility>>
        +getConnection() Connection
        +fetchMenuItems() List~MenuItem~
        +saveOrder(order) int
    }

    class Receipt {
        <<Static Utility>>
        +formatReceipt(order, orderId) String
        +saveReceiptToFile(text, orderId) File
    }

    class RestaurantBillingApp {
        <<JFrame GUI>>
        -Order currentOrder
        -JTable orderTable
        +handleAddToOrder()
        +handleRemoveSelected()
        +handleNewOrder()
        +handleGenerateBill()
    }

    MenuItem <|-- FoodItem
    MenuItem <|-- BeverageItem
    OrderItem --> MenuItem
    Order "1" *-- "0..*" OrderItem
    OrderItem ..> InvalidQuantityException : throws
    RestaurantBillingApp --> Order
    RestaurantBillingApp --> DatabaseManager
    RestaurantBillingApp --> Receipt
```

---

### 4. Entity-Relationship (ER) & Database Schema

```mermaid
erDiagram
    MENU_ITEMS {
        int item_id PK
        string name
        string category
        double price
        boolean is_available
    }
    ORDERS {
        int order_id PK
        string customer_name
        datetime order_date
        double subtotal
        double cgst
        double sgst
        double grand_total
    }
    ORDER_ITEMS {
        int order_item_id PK
        int order_id FK
        string item_name
        double price
        int quantity
        double total
    }

    ORDERS ||--o{ ORDER_ITEMS : contains
```

---

### 5. Module Descriptions

| Module Name | Core Files | Responsibility |
| :--- | :--- | :--- |
| **Domain Models** | `MenuItem.java`, `FoodItem.java`, `BeverageItem.java`, `OrderItem.java`, `Order.java` | Represents real-world entities. Enforces price validation, quantity checks, and exact Indian restaurant tax formulas (5% split). |
| **Exception Handling** | `InvalidQuantityException.java` | Custom checked exception thrown when a user inputs negative or zero quantities. |
| **Data Access Layer** | `DatabaseManager.java` | Manages MySQL JDBC connection pooling, prepared statements for SQL injection prevention, and offline simulation fallback. |
| **Presentation Layer** | `RestaurantBillingApp.java` | Responsive Java Swing user interface featuring interactive `JComboBox`, non-editable `JTable`, and event-driven action listeners. |
| **Reporting & Export** | `Receipt.java` | Formats itemized summaries into monospace strings and writes persistent disk records (`receipt_<id>.txt`). |

---

### 6. Conclusion
The **Restaurant Billing System** successfully fulfills all VTU Mini-Project guidelines by demonstrating mastery of Java Swing, JDBC, SQL schema design, and Object-Oriented software engineering. The implementation resolves all common UI threading and event-binding pitfalls to provide a production-grade user experience.
