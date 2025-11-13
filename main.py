class Patient:
    def __init__(self, name, age, medical_history=None):
        self.name = name
        self.age = age
        self.__medical_history = medical_history or []

    def _get_medical_history(self):
        return self.__medical_history

    def _add_diagnosis(self, diagnosis):
        self.__medical_history.append(diagnosis)


class Doctor:
    def view_medical_history(self, patient):
        history = patient._get_medical_history()
        print(f"{patient.name} tibbiy tarixi:")
        for record in history:
            print(f"- {record}")

    def add_diagnosis(self, patient, diagnosis):
        patient._add_diagnosis(diagnosis)
        print(f"{patient.name} bemorga '{diagnosis}' tashxisi qo‘shildi.")


class Receptionist:
    def view_patient_info(self, patient, appointment_time):
        print(f"Bemor: {patient.name}, Uchrashuv vaqti: {appointment_time}")


patient1 = Patient("Ali", 30)
doctor = Doctor()
receptionist = Receptionist()

receptionist.view_patient_info(patient1, "14:30")
doctor.add_diagnosis(patient1, "Gripp")
doctor.add_diagnosis(patient1, "Isitma")
doctor.view_medical_history(patient1)
