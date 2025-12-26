def audit_energy_usage(filename):
    room_totals = {}
    power_hogs = []

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            if not line:                  # skip empty lines
                continue

            parts = line.split(",")
            if len(parts) < 4:            # skip bad format lines
                continue

            appliance = parts[0].strip()
            room = parts[1].strip()
            day_str = parts[2].strip()
            night_str = parts[3].strip()

            try:
                day = float(day_str)
                night = float(night_str)
                total = day + night

                # Add to room total
                if room in room_totals:
                    room_totals[room] += total
                else:
                    room_totals[room] = total

                # Save power hog if total > 10 kWh
                if total > 10.0:
                    power_hogs.append(f"{appliance} ({total} kWh)")

            except ValueError:
                # Skip lines with bad numbers (like "Missing", "Data")
                continue

    return room_totals, power_hogs


def save_energy_report(room_totals, power_hogs):
    with open("energy_report.txt", "w") as file:
        file.write("ROOM ENERGY CONSUMPTION (kWh)\n")
        file.write("-----------------------------\n")

        # Write rooms in the exact order you want
        order = ["LivingRoom", "Kitchen", "Garage", "Bedroom"]
        for room in order:
            if room in room_totals:
                total = room_totals[room]
                # Show one decimal place (like 16.5, 4.5, etc.)
                file.write(f"{room}: {total:.1f}\n")

        file.write("\n")
        file.write("POWER HOGS (> 10 kWh)\n")
        file.write("---------------------\n")

        # Write each power hog
        for hog in power_hogs:
            file.write(f"{hog}\n")


# Main part - run the functions
room_totals, power_hogs = audit_energy_usage("energy_log.txt")
save_energy_report(room_totals, power_hogs)