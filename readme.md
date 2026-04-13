# Hospital Blood Bank Management System (Python)

A robust, CLI-based management system designed to handle blood donations and requests with high precision. This project demonstrates advanced **Object-Oriented Programming (OOP)** principles and implements real-world medical protocols like **FIFO inventory management** and **Blood Compatibility Logic**.

---

##  Key Features

* **OOP Architecture:** Built using Inheritance, Encapsulation, and Abstraction for a clean, modular code structure.
* **FIFO Inventory:** Implements "First-In, First-Out" logic to ensure blood units are dispatched based on donation sequence, preventing spoilage.
* **Medical Compatibility Engine:** Intelligent dispatch system that cross-matches donor types (e.g., using O- as a universal donor) when specific groups are out of stock.
* **Unique Traceability:** Every blood bag is assigned a unique **Unit ID (UUID)** linked to the donor's contact details for audit purposes.
* **Live Ledger:** A comprehensive reporting tool to view all active donors and current stock levels in a formatted table.
* **System Maintenance:** Built-in functionality to securely clear the ledger and reset the system.

---

##  Logic & Design Patterns

### 1. Object-Oriented Pillars
- **Inheritance:** The `BloodUnit` class inherits shared identity attributes from the `Person` base class.
- **Encapsulation:** The `BloodBank` class protects the `inventory` dictionary, allowing modification only through validated methods.
- **Abstraction:** Complex compatibility rules are abstracted into a simple mapping logic, hiding medical complexity from the user interface.

### 2. The FIFO Mechanism
The system utilizes a **Queue-based approach** within a dictionary of lists. When blood is donated, it is appended to the tail. When dispatched, the system uses `.pop(0)` to remove the oldest available unit, ensuring optimal inventory rotation.

---

##  How to Use

1. **Register Donation:** Enter the donor's name, blood group, and contact number. The system generates a unique Unit ID.
2. **Process Request:** Enter the patient's blood group and required units. The system will check for an exact match or compatible alternatives.
3. **View Ledger:** Display a formatted table of every donor currently in the system.
4. **Stock Summary:** Get a quick count of units available for each blood type.
5. **Clear Ledger:** Perform a system reset (requires confirmation).

---

## Technical Stack

- **Language:** Python 3.x
- **Modules used:** `datetime` (Timestamping), `uuid` (Unique Identification).
- **Interface:** Command Line Interface (CLI).

---

## Code Structure Overview

| Class | Responsibility |
| :--- | :--- |
| `BloodGroupLogic` | Stores medical compatibility rules. |
| `Person` | Base class for human attributes (Name/Group). |
| `BloodUnit` | Data model for an individual bag of blood. |
| `BloodBank` | The controller engine (Inventory & Logic). |
| `run_system()` | The CLI Presentation Layer. |

---

## 🔧 Installation

1. Ensure you have **Python 3.x** installed.
2. Copy the script content into a file named `blood_bank.py`.
3. Run the script via terminal:
   ```bash
   python blood_bank.py