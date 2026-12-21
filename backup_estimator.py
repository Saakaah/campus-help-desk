# Backup Estimator Program for Campus Computer Lab

def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            else:
                print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")

def get_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            else:
                print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def main():
    print("Campus Lab Backup Estimator")

    num_files = get_positive_int("Enter number of files to backup: ")

    total_mb = 0.0
    for i in range(1, num_files + 1):
        size = get_positive_float(f"Enter size of file {i} in MB: ")
        total_mb = total_mb + size

    storage_gb = get_positive_float("Enter available storage in GB: ")
    speed_mbps = get_positive_float("Enter transfer speed in Mbps: ")

    available_mb = storage_gb * 1024
    time_seconds = (total_mb * 8) / speed_mbps

    print()
    print(f"Total backup size: {total_mb:.2f} MB")
    print(f"Available storage: {available_mb:.2f} MB")
    print(f"Estimated backup time: {time_seconds:.2f} seconds")

    if total_mb <= available_mb:
        print("Result: The backup fits in the available storage.")
        # Extra feature: low space warning if backup uses 80 percent or more
        usage_percent = (total_mb / available_mb) * 100
        if usage_percent >= 80:
            print(f"Warning: Low space after backup ({usage_percent:.1f}% of storage used).")
    else:
        shortage = total_mb - available_mb
        print(f"Result: The backup does not fit. You need {shortage:.2f} MB more space.")

if __name__ == "__main__":
    main()
"" 
"# Tested low space warning feature on branch" 
