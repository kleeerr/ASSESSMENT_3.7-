# ==============================================
#               LETTERTIME
#          CLAIRE A. VILLASOR
# ==============================================

name = "CLAIRE A. VILLASOR"

# Extract unique letters and exclude symbols
letters = []

for char in name:
    if char.isalpha() and char.upper() not in letters:
        letters.append(char.upper())

original_letters = letters.copy()
sorted_letters = None

RUN_SIZE = 4


# ----------------------------------------------
# INSERTION SORT
# ----------------------------------------------

def insertion_sort(data):
    arr = data.copy()

    for i in range(1, len(arr)):
        current = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > current:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = current

    return arr


# ----------------------------------------------
# MERGE SORTED RUNS
# ----------------------------------------------

def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# ----------------------------------------------
# TIMSORT
# ----------------------------------------------

def tim_sort(data):
    runs = []

    # Divide letters into small runs
    for start in range(0, len(data), RUN_SIZE):
        run = data[start:start + RUN_SIZE]
        runs.append(insertion_sort(run))

    # Merge the sorted runs
    while len(runs) > 1:
        merged_runs = []

        for i in range(0, len(runs), 2):

            if i + 1 < len(runs):
                merged = merge(runs[i], runs[i + 1])
                merged_runs.append(merged)
            else:
                merged_runs.append(runs[i])

        runs = merged_runs

    return runs[0] if runs else []


# ----------------------------------------------
# MAIN MENU
# ----------------------------------------------

while True:

    print("\n" + "=" * 42)
    print("             LETTERTIME")
    print("       LETTER SORTING PROGRAM")
    print("=" * 42)
    print("Name: CLAIRE A. VILLASOR")
    print("-" * 42)
    print("[1] View Letter Collection")
    print("[2] Sort & Display Letters")
    print("[3] Exit")
    print("=" * 42)

    choice = input("Enter option: ")

    # OPTION 1
    if choice == "1":

        print("\n" + "-" * 42)
        print("         LETTER COLLECTION")
        print("-" * 42)
        print("Full Name:", name)
        print("Unsorted Letters:", original_letters)
        print("Total Unique Letters:", len(original_letters))
        print("-" * 42)

    # OPTION 2
    elif choice == "2":

        sorted_letters = tim_sort(original_letters)

        print("\n" + "=" * 42)
        print("          SORTING RESULTS")
        print("=" * 42)
        print("Original Letters:", original_letters)
        print("Sorted Letters:  ", sorted_letters)
        print("-" * 42)
        print("Sorting Method: TimSort")
        print("Order: Alphabetical (A-Z)")
        print("Unique Letters:", len(original_letters))
        print("=" * 42)

    # OPTION 3
    elif choice == "3":

        print("\n" + "=" * 42)
        print("LETTERTIME CLOSED")
        print("Thank you!")
        print("=" * 42)
        break

    # INVALID INPUT
    else:
        print("\nInvalid option. Please choose 1, 2, or 3.")