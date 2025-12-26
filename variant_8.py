def audit_energy_usage(filename):
    room_totals = {}
    power_hogs = []

    try:
        with open(filename, "r") as file:
            for line in file:
                parts = line.strip().split(",")

                appliance, room, day_usage_str, night_usage_str = parts

                try:
                    day_usage = float(day_usage_str)
                    night_usage = float(night_usage_str)
                    total_usage = day_usage + night_usage
                    room_totals[room] = room_totals.get(room, 0) + total_usage

                    if total_usage > 10.0:
                        power_hogs.append(f"{appliance} ({total_usage} kWh)")
                       

                except ValueError:
                    print(f"Error: {day_usage_str} or {night_usage_str} is not a number")
                    continue
    except FileNotFoundError:
            print(f"Error: The file '{filename}' was not found.")
                       
    return room_totals, power_hogs


def save_energy_report(room_totals, power_hogs):
    with open('energy_report.txt', 'w') as out_file:
        out_file.write("ROOM ENERGY CONSUMPTION (kWh)\n")
        out_file.write("-" * 29 + "\n")
        for room, total in room_totals.items():
            out_file.write(f"{room}: {total:.1f}\n")

        out_file.write("\n")
        out_file.write("POWER HOGS (> 10 kWh)\n")
        out_file.write("-" * 21 + "\n")
        for hog in power_hogs:
            out_file.write(f"{hog}\n")

totals, hogs = audit_energy_usage('energy_log.txt')
save_energy_report(totals, hogs)
print("Successfully done")


        


       



            



