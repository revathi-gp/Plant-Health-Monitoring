
# Simple Plant Health Checker

print("Plant Health Monitoring System")

temperature = float(input("Enter temperature: "))
humidity = float(input("Enter humidity: "))

if temperature > 35 or humidity < 30:
    print("Warning: Plant may be under stress!")
else:
    print("Plant conditions look normal.")

print("Monitoring completed.")
