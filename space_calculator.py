
# ArchiFlow - Architectural Space Calculator
# Preliminary architectural planning tool

import math

def calculate_space(length, width, area_per_person, circulation):
    if not all(math.isfinite(v) for v in (length, width, area_per_person, circulation)):
        raise ValueError('Inputs must be finite.')
    if length <= 0 or width <= 0 or area_per_person <= 0:
        raise ValueError("Dimensions and area per person must be positive.")
    if not 0 <= circulation < 100:
        raise ValueError("Circulation must be at least 0 and below 100 percent.")

    gross_area = length * width
    circulation_area = gross_area * circulation / 100
    usable_area = gross_area - circulation_area
    capacity = math.floor(usable_area / area_per_person)

    return {
        "Gross area (m2)": round(gross_area, 2),
        "Circulation area (m2)": round(circulation_area, 2),
        "Usable area (m2)": round(usable_area, 2),
        "Estimated capacity": capacity
    }

if __name__ == "__main__":
    print("Welcome to ArchiFlow")

    try:
        length = float(input("Space length (m): "))
        width = float(input("Space width (m): "))
        area = float(input("Area per person (m2): "))
        circulation = float(input("Circulation percentage: "))

        results = calculate_space(length, width, area, circulation)

        for key, value in results.items():
            print(f"{key}: {value}")

    except ValueError as error:
        print(error)

    print("Preliminary estimates only. Verify local building codes.")
