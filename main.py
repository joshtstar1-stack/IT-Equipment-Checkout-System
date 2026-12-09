# Assignment 4: IT Equipment Checkout System


class Employee:
    def __init__(self, employee_id, name, department):
        self.employee_id = employee_id
        self.name = name
        self.department = department

    def __str__(self):
        return f"{self.employee_id} - {self.name} - {self.department}"


class Device:
    def __init__(self, device_id, device_name, device_type):
        self.device_id = device_id
        self.device_name = device_name
        self.device_type = device_type
        self.available = True
        self.assigned_to = None

    def __str__(self):
        if self.available:
            status = "Available"
        else:
            status = f"Checked Out to {self.assigned_to.name}"

        return (
            f"{self.device_id} - {self.device_name} - "
            f"{self.device_type} - {status}"
        )

    def checkout(self, employee):
        if self.available:
            self.available = False
            self.assigned_to = employee
            return True

        return False

    def return_device(self):
        if not self.available:
            self.available = True
            self.assigned_to = None
            return True

        return False


employees = []
devices = []


def find_employee(employee_id):
    for employee in employees:
        if employee.employee_id.lower() == employee_id.lower():
            return employee

    return None


def find_device(device_id):
    for device in devices:
        if device.device_id.lower() == device_id.lower():
            return device

    return None


def add_employee():
    employee_id = input("Employee ID: ").strip()

    if employee_id == "":
        print("Employee ID cannot be empty.")
        return

    if find_employee(employee_id) is not None:
        print("An employee with that ID already exists.")
        return

    name = input("Employee Name: ").strip()
    department = input("Department: ").strip()

    employee = Employee(employee_id, name, department)
    employees.append(employee)

    print("Employee added successfully.")


def add_device():
    device_id = input("Device ID: ").strip()

    if device_id == "":
        print("Device ID cannot be empty.")
        return

    if find_device(device_id) is not None:
        print("A device with that ID already exists.")
        return

    device_name = input("Device Name: ").strip()
    device_type = input("Device Type: ").strip()

    device = Device(device_id, device_name, device_type)
    devices.append(device)

    print("Device added successfully.")


def view_employees():
    if len(employees) == 0:
        print("No employees have been registered.")
        return

    print("\nEMPLOYEES")

    for employee in employees:
        print(employee)


def view_devices():
    if len(devices) == 0:
        print("No devices have been registered.")
        return

    print("\nDEVICES")

    for device in devices:
        print(device)


def checkout_device():
    device_id = input("Device ID: ").strip()
    device = find_device(device_id)

    if device is None:
        print("Device not found.")
        return

    employee_id = input("Employee ID: ").strip()
    employee = find_employee(employee_id)

    if employee is None:
        print("Employee not found.")
        return

    if device.checkout(employee):
        print("Device checked out successfully.")
    else:
        print(f"Device is already checked out to {device.assigned_to.name}.")


def return_device():
    device_id = input("Device ID: ").strip()
    device = find_device(device_id)

    if device is None:
        print("Device not found.")
        return

    if device.return_device():
        print("Device returned successfully.")
    else:
        print("Device is already available.")


def search_device():
    device_id = input("Device ID: ").strip()
    device = find_device(device_id)

    if device is None:
        print("Device not found.")
    else:
        print(device)


def display_menu():
    print("\nIT EQUIPMENT CHECKOUT SYSTEM")
    print()
    print("1. Add Employee")
    print("2. Add Device")
    print("3. View Employees")
    print("4. View Devices")
    print("5. Check Out Device")
    print("6. Return Device")
    print("7. Search Device")
    print("8. Exit")


def main():
    while True:
        display_menu()
        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            add_employee()
        elif choice == "2":
            add_device()
        elif choice == "3":
            view_employees()
        elif choice == "4":
            view_devices()
        elif choice == "5":
            checkout_device()
        elif choice == "6":
            return_device()
        elif choice == "7":
            search_device()
        elif choice == "8":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
