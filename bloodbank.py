import datetime
import uuid

# --- 1. MEDICAL LOGIC LAYER ---
class BloodGroupLogic:
    """Centralized rules for blood compatibility and validation."""
    # MAP defines: "Patient Group": [List of Compatible Donor Groups]
    MAP = {
        "O-": ["O-"],
        "O+": ["O-", "O+"],
        "A-": ["O-", "A-"],
        "A+": ["O-", "O+", "A-", "A+"],
        "B-": ["O-", "B-"],
        "B+": ["O-", "O+", "B-", "B+"],
        "AB-": ["O-", "A-", "B-", "AB-"],
        "AB+": ["O-", "O+", "A-", "A+", "B-", "B+", "AB-", "AB+"]
    }

# --- 2. DATA MODEL LAYER (OOPS: Inheritance) ---
class Person:
    """Base class for identity."""
    def __init__(self, name, blood_group):
        self.name = name.title()
        self.blood_group = blood_group.upper()

class BloodUnit(Person):
    """Represents a unique bag of blood (Inherits from Person)."""
    def __init__(self, name, blood_group, contact):
        super().__init__(name, blood_group)
        self.contact = contact
        self.unit_id = str(uuid.uuid4())[:8].upper() # Unique 8-char ID
        self.entry_date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

# --- 3. SYSTEM ENGINE (OOPS: Encapsulation & FIFO Logic) ---
class BloodBank:
    """Handles the storage, retrieval, and logic of the blood bank."""
    def __init__(self):
        # Dictionary of lists: Each list acts as a Queue for FIFO
        self.inventory = {group: [] for group in BloodGroupLogic.MAP}

    def register_donation(self, name, group, contact):
        group = group.upper()
        if group in self.inventory:
            unit = BloodUnit(name, group, contact)
            self.inventory[group].append(unit) # Add to end of list
            print(f"\n[SUCCESS] Unit #{unit.unit_id} stored. Donor: {unit.name}")
        else:
            print(f"\n[ERROR] Invalid blood group: {group}")

    def list_all_donors(self):
        """Displays the full ledger of all active units."""
        print("\n" + "="*75)
        print(f"{'UNIT ID':<10} | {'GROUP':<7} | {'DONOR NAME':<20} | {'CONTACT':<15}")
        print("="*75)
        
        found_any = False
        for group in self.inventory:
            for unit in self.inventory[group]:
                print(f"{unit.unit_id:<10} | {unit.blood_group:<7} | {unit.name:<20} | {unit.contact:<15}")
                found_any = True
        
        if not found_any:
            print(" No records found. Ledger is currently empty.")
        print("="*75)

    def dispatch_blood(self, patient_group, units_needed):
        """Fulfills requests using medical compatibility and FIFO logic."""
        patient_group = patient_group.upper()
        if patient_group not in BloodGroupLogic.MAP:
            print("\n[ERROR] Invalid patient blood group.")
            return

        # Identify all groups compatible with the patient
        compatible_groups = BloodGroupLogic.MAP[patient_group]
        
        # Calculate total available units across all compatible groups
        total_available = sum(len(self.inventory[g]) for g in compatible_groups)

        if total_available < units_needed:
            print(f"\n[DENIED] Shortage: Only {total_available} compatible units found.")
            return

        print(f"\n--- DISPATCHING {units_needed} COMPATIBLE UNITS ---")
        dispatched_count = 0
        
        # Iterate through compatible groups and pop from the front (FIFO)
        for group in compatible_groups:
            while self.inventory[group] and dispatched_count < units_needed:
                # Remove the oldest donor unit
                unit = self.inventory[group].pop(0) 
                print(f" > Unit #{unit.unit_id} ({unit.blood_group}) | Donor: {unit.name} | Phone: {unit.contact}")
                dispatched_count += 1
        
        print(f"\n[STATUS] Request for {patient_group} successfully fulfilled.")

    def clear_entire_ledger(self):
        """Wipes the database after a safety confirmation."""
        confirm = input("\n[WARNING] Are you sure you want to delete ALL data? (yes/no): ").lower()
        if confirm == 'yes':
            self.inventory = {group: [] for group in BloodGroupLogic.MAP}
            print("\n[SUCCESS] System reset. All records have been cleared.")
        else:
            print("\n[ABORTED] Records remain intact.")

# --- 4. PRESENTATION LAYER (CLI Interface) ---
def run_system():
    bank = BloodBank()
    
    while True:
        print("\n" + "*"*40)
        print("  METRO HOSPITAL: BLOOD MANAGEMENT")
        print("*"*40)
        print(" 1. Register Donation")
        print(" 2. Process Blood Request")
        print(" 3. View Full Donor Ledger")
        print(" 4. Clear Entire Ledger")
        print(" 5. Exit System")
        print("*"*40)
        
        choice = input("\nEnter Option (1-5): ")

        if choice == "1":
            print("\n[DONATION ENTRY]")
            name = input("Donor Full Name: ")
            group = input("Blood Group: ")
            phone = input("Contact Number: ")
            bank.register_donation(name, group, phone)

        elif choice == "2":
            print("\n[REQUEST PROCESSING]")
            group = input("Patient's Blood Group: ")
            try:
                qty = int(input("Number of Units Needed: "))
                bank.dispatch_blood(group, qty)
            except ValueError:
                print("[ERROR] Please enter a valid number for units.")

        elif choice == "3":
            bank.list_all_donors()

        elif choice == "4":
            bank.clear_entire_ledger()

        elif choice == "5":
            print("\nSystem shutting down. Logged out.")
            break
        else:
            print("\n[!] Invalid input. Choose 1 to 5.")

if __name__ == "__main__":
    run_system()