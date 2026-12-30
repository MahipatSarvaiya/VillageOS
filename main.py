# Village configuration
from farmer import Farmer
from tractor import Tractor
from task import Task
from village_valid import validate_village

OPENING_TIME = 8
CLOSING_TIME = 16
COST_PER_HOUR = 500

breakdown_hours = 0


farmers = [
    Farmer("Ravi", 5, 5000, "Plant wheat"),
    Farmer("Amit", 3, 2000, "Prepare soil"),
    Farmer("Kiran", 8, 8000, "Harvest cotton"),
    Farmer("Dev", 2, 1000, "Transport crops"),
    Farmer("Rahul", 6, 4000, "Plant maize")
]

task1 = Task(farmers[0], "Plough field", 2, 2)

tractors = [
    Tractor("T1"),
    Tractor("T2")
]
tractors[1].break_down(10, 3)

try:
    validate_village(CLOSING_TIME,
                     OPENING_TIME,
                     tractors,
                     COST_PER_HOUR,
                     breakdown_hours)

except ValueError as error:
    print(f"Simulation Error: {error}")

else:
    working_hours = CLOSING_TIME - OPENING_TIME

    original_capacity = working_hours * len(tractors)

    total_capacity = original_capacity - breakdown_hours

    maximum_cost = total_capacity * COST_PER_HOUR

    capacity_loss = (breakdown_hours / original_capacity) * 100

    print("===== VillageOS =====")
    for farmer in farmers:
        print(f"Name: {farmer.name}")
        print(f"Land: {farmer.land_acres} acres")
        print(f"Budget: Rs. {farmer.budget:,.2f}")
        print(f"Goal: {farmer.goal}")
        print("-" * 25)

    print("\n===== Tractor Affordability =====")

    for farmer in farmers:
        result = farmer.can_afford(3, COST_PER_HOUR)

        print(f"{farmer.name}: {result}")

print("\n===== Tractor Status =====")

for hour in range(OPENING_TIME, CLOSING_TIME):

    print(f"\nTime: {hour:02d}:00")

    for tractor in tractors:

        if tractor.is_available(hour):
            status = "Available"
        else:
            status = "Broken"

        print(f"{tractor.tractor_id}: {status}")











