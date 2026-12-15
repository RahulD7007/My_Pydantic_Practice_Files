from pydantic import BaseModel

class Address(BaseModel):

    city: str
    state: str
    pin: str

class Patient(BaseModel):

    name: str
    gender: str
    age: int
    address: Address

address_dict = {'city': 'gurgaon', 'state': 'haryana', 'pin': '122001'}

address1 = Address(**address_dict)

patient_dict = {'name': 'nitish', 'gender': 'male', 'age': 35, 'address': address1}

patient1 = Patient(**patient_dict)

# 1. Keep only these fields
temp = patient1.model_dump(include={"name", "email"})

# 2. Keep everything EXCEPT these
temp = patient1.model_dump(exclude={"password"})

# 3. Nested model — keep only part of the nested dict
temp = patient1.model_dump(include={"contact_details": {"email"}})

# 4. Just want everything? Drop the argument entirely
temp = patient1.model_dump()

print(temp)
print(type(temp))


# Better organization of related data (e.g., vitals, address, insurance)

# Reusability: Use Vitals in multiple models (e.g., Patient, MedicalRecord)

# Readability: Easier for developers and API consumers to understand

# Validation: Nested models are validated automatically—no extra work needed
