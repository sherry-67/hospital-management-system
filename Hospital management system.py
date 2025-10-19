
# hospital_management_system.py

import json
import os

# --------------------------
# Models
# --------------------------

class Patient:
    def __init__(self, patient_id, name, age, gender, ailment):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.ailment = ailment

    def to_dict(self):
        return self.__dict__


class Doctor:
    def __init__(self, doctor_id, name, specialty):
        self.doctor_id = doctor_id
        self.name = name
        self.specialty = specialty

    def to_dict(self):
        return self.__dict__


class Appointment:
    def __init__(self, appointment_id, patient_id, doctor_id, date):
        self.appointment_id = appointment_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.date = date

    def to_dict(self):
        return self.__dict__


# --------------------------
# Utility Functions
# --------------------------

def load_data(filename):
    if not os.path.exists(filename):
        return []
    with open(filename, 'r') as file:
        return json.load(file)

def save_data(filename, data):
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)


# --------------------------
# Services
# --------------------------

def add_patient():
    print("\n--- Add Patient ---")
    pid = input("Enter Patient ID: ")
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    gender = input("Enter Gender: ")
    ailment = input("Enter Ailment: ")

    patient = Patient(pid, name, age, gender, ailment)
    patients = load_data("patients.json")
    patients.append(patient.to_dict())
    save_data("patients.json", patients)

    print("✅ Patient added successfully!")


def view_patients():
    print("\n--- Patient List ---")
    patients = load_data("patients.json")
    if not patients:
        print("No patients found.")
        return
    for p in patients:
        print(f"ID: {p['patient_id']}, Name: {p['name']}, Age: {p['age']}, Gender: {p['gender']}, Ailment: {p['ailment']}")


def add_doctor():
    print("\n--- Add Doctor ---")
    did = input("Enter Doctor ID: ")
    name = input("Enter Name: ")
    specialty = input("Enter Specialty: ")

    doctor = Doctor(did, name, specialty)
    doctors = load_data("doctors.json")
    doctors.append(doctor.to_dict())
    save_data("doctors.json", doctors)

    print("✅ Doctor added successfully!")


def view_doctors():
    print("\n--- Doctor List ---")
    doctors = load_data("doctors.json")
    if not doctors:
        print("No doctors found.")
        return
    for d in doctors:
        print(f"ID: {d['doctor_id']}, Name: {d['name']}, Specialty: {d['specialty']}")


def book_appointment():
    print("\n--- Book Appointment ---")
    aid = input("Enter Appointment ID: ")
    pid = input("Enter Patient ID: ")
    did = input("Enter Doctor ID: ")
    date = input("Enter Date (YYYY-MM-DD): ")

    appointment = Appointment(aid, pid, did, date)
    appointments = load_data("appointments.json")
    appointments.append(appointment.to_dict())
    save_data("appointments.json", appointments)

    print("✅ Appointment booked successfully!")


def view_appointments():
    print("\n--- Appointment List ---")
    appointments = load_data("appointments.json")
    if not appointments:
        print("No appointments found.")
        return
    for a in appointments:
        print(f"ID: {a['appointment_id']}, Patient ID: {a['patient_id']}, Doctor ID: {a['doctor_id']}, Date: {a['date']}")


# --------------------------
# Main Menu
# --------------------------

def main_menu():
    while True:
        print("\n=== Hospital Management System ===")
        print("1. Add Patient")
        print("2. View Patients")
        print("3. Add Doctor")
        print("4. View Doctors")
        print("5. Book Appointment")
        print("6. View Appointments")
        print("7. Exit")

        choice = input("Select an option: ")

        if choice == '1':
            add_patient()
        elif choice == '2':
            view_patients()
        elif choice == '3':
            add_doctor()
        elif choice == '4':
            view_doctors()
        elif choice == '5':
            book_appointment()
        elif choice == '6':
            view_appointments()
        elif choice == '7':
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.")


# --------------------------
# Entry Point
# --------------------------

if __name__== "__main__":
   main_menu()