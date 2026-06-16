# YourLastName Adaptive Model Program

print("=== Kava Adaptive Model ===")

phases = []

num_phases = int(input("Enter the number of phases in your model: "))

for i in range(num_phases):
    print(f"\nEnter details for Phase {i + 1}")
    
    phase_name = input("Phase Name: ")
    phase_description = input("Phase Description: ")
    
    phases.append((phase_name, phase_description))

print("\n=== Model Summary ===")

for index, phase in enumerate(phases, start=1):
    print(f"Phase {index}: {phase[0]} - {phase[1]}")

print("\nAdaptive Model Successfully Created!")