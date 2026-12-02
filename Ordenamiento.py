
# Import the tkinter library to create the graphical interface.
import tkinter as tk

# Import messagebox to display error and information messages.
from tkinter import messagebox

# Import random to generate sample numbers.
import random


# Define the Bubble Sort algorithm.
def bubble_sort(data):
    # Create a copy to preserve the original list.
    arr = data.copy()
    # Get the number of elements in the list.
    n = len(arr)
    # Repeat the process until all elements are sorted.
    for i in range(n):
        # Compare adjacent elements in the unsorted section.
        for j in range(0, n - i - 1):
            # Swap elements when they are in the wrong order.
            if arr[j] > arr[j + 1]:
                # Store the current element temporarily.
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    # Return the sorted list.
    return arr


# Define the Quick Sort algorithm.
def quick_sort(data):
    # Create a copy of the input list.
    arr = data.copy()

    # Define the recursive sorting function.
    def sort(items):
        # Return the list when it has zero or one element.
        if len(items) <= 1:
            return items
        # Select the middle element as the pivot.
        pivot = items[len(items) // 2]
        # Store values smaller than the pivot.
        left = [x for x in items if x < pivot]
        # Store values equal to the pivot.
        middle = [x for x in items if x == pivot]
        # Store values greater than the pivot.
        right = [x for x in items if x > pivot]
        # Sort both sides and combine the results.
        return sort(left) + middle + sort(right)

    # Return the recursively sorted list.
    return sort(arr)


# Define the Shell Sort algorithm.
def shell_sort(data):
    # Create a copy of the input list.
    arr = data.copy()
    # Start with a gap equal to half the list length.
    gap = len(arr) // 2
    # Continue until the gap becomes zero.
    while gap > 0:
        # Visit each element after the current gap.
        for i in range(gap, len(arr)):
            # Store the element to be inserted.
            temp = arr[i]
            # Start comparing with the element at the gap.
            j = i
            # Shift larger elements to the right.
            while j >= gap and arr[j - gap] > temp:
                # Move the larger element forward.
                arr[j] = arr[j - gap]
                # Move backward by one gap.
                j -= gap
            # Insert the stored element in its correct position.
            arr[j] = temp
        # Reduce the gap by half.
        gap //= 2
    # Return the sorted list.
    return arr


# Define the Radix Sort algorithm for non-negative integers.
def radix_sort(data):
    # Create a copy of the input list.
    arr = data.copy()
    # Return immediately if the list is empty.
    if not arr:
        return arr
    # Reject negative numbers because this version supports non-negative integers.
    if any(x < 0 for x in arr):
        raise ValueError("Radix requiere números enteros no negativos.")
    # Find the largest number in the list.
    maximum = max(arr)
    # Start processing the units digit.
    exp = 1
    # Process each digit position until no digits remain.
    while maximum // exp > 0:
        # Create ten buckets for digits from zero to nine.
        output = [0] * len(arr)
        # Create a counter for each possible digit.
        count = [0] * 10
        # Count the occurrences of the current digit.
        for number in arr:
            # Extract the digit at the current position.
            digit = (number // exp) % 10
            # Increase the corresponding digit count.
            count[digit] += 1
        # Convert counts into cumulative positions.
        for i in range(1, 10):
            # Accumulate the previous digit count.
            count[i] += count[i - 1]
        # Traverse backward to preserve the sorting order.
        for number in reversed(arr):
            # Extract the current digit.
            digit = (number // exp) % 10
            # Place the number in its correct output position.
            output[count[digit] - 1] = number
            # Decrease the position counter.
            count[digit] -= 1
        # Replace the original working list with the result.
        arr = output
        # Move to the next digit position.
        exp *= 10
    # Return the sorted list.
    return arr


# Define the Intercalation algorithm for two sorted runs.
def intercalation_sort(data):
    # Create a copy of the input list.
    arr = data.copy()
    # Split the list into two parts.
    middle = len(arr) // 2
    # Store the first part.
    left = arr[:middle]
    # Store the second part.
    right = arr[middle:]
    # Sort each part before intercalating.
    left.sort()
    # Sort the second part.
    right.sort()
    # Create a list to store the merged result.
    result = []
    # Initialize the index for the left part.
    i = 0
    # Initialize the index for the right part.
    j = 0
    # Compare elements while both parts have values.
    while i < len(left) and j < len(right):
        # Add the smaller left element first.
        if left[i] <= right[j]:
            # Append the selected left element.
            result.append(left[i])
            # Advance the left index.
            i += 1
        else:
            # Append the selected right element.
            result.append(right[j])
            # Advance the right index.
            j += 1
    # Append any remaining left elements.
    result.extend(left[i:])
    # Append any remaining right elements.
    result.extend(right[j:])
    # Return the merged result.
    return result


# Define the Direct Merge Sort algorithm.
def direct_merge_sort(data):
    # Return the list directly when it has at most one element.
    if len(data) <= 1:
        return data.copy()
    # Find the middle position of the list.
    middle = len(data) // 2
    # Recursively sort the left half.
    left = direct_merge_sort(data[:middle])
    # Recursively sort the right half.
    right = direct_merge_sort(data[middle:])
    # Create a list for the merged result.
    result = []
    # Initialize the left index.
    i = 0
    # Initialize the right index.
    j = 0
    # Merge both sorted halves.
    while i < len(left) and j < len(right):
        # Select the smaller element from the left half.
        if left[i] <= right[j]:
            # Add the left element to the result.
            result.append(left[i])
            # Advance the left index.
            i += 1
        else:
            # Add the right element to the result.
            result.append(right[j])
            # Advance the right index.
            j += 1
    # Add the remaining left elements.
    result.extend(left[i:])
    # Add the remaining right elements.
    result.extend(right[j:])
    # Return the merged list.
    return result


# Define the Natural Merge Sort algorithm.
def natural_merge_sort(data):
    # Create a copy of the input list.
    arr = data.copy()
    # Continue merging until only one sorted run remains.
    while True:
        # Create a list to store detected sorted runs.
        runs = []
        # Start at the beginning of the list.
        i = 0
        # Find all naturally ordered runs.
        while i < len(arr):
            # Mark the start of the current run.
            start = i
            # Extend the run while values remain in ascending order.
            while i + 1 < len(arr) and arr[i] <= arr[i + 1]:
                # Move to the next element in the run.
                i += 1
            # Save the detected sorted run.
            runs.append(arr[start:i + 1])
            # Move to the next run.
            i += 1
        # Stop when the entire list is already one sorted run.
        if len(runs) <= 1:
            return arr
        # Create a list to store the merged runs.
        merged = []
        # Process the runs in pairs.
        for k in range(0, len(runs), 2):
            # Copy an unpaired final run.
            if k + 1 >= len(runs):
                merged.extend(runs[k])
            else:
                # Merge the current pair of sorted runs.
                merged.extend(merge_two(runs[k], runs[k + 1]))
        # Use the merged runs for the next pass.
        arr = merged


# Define a helper function to merge two sorted lists.
def merge_two(left, right):
    # Create a list for the merged values.
    result = []
    # Initialize the left index.
    i = 0
    # Initialize the right index.
    j = 0
    # Compare elements until one list is exhausted.
    while i < len(left) and j < len(right):
        # Choose the smaller element from the left list.
        if left[i] <= right[j]:
            # Add the selected left element.
            result.append(left[i])
            # Advance the left index.
            i += 1
        else:
            # Add the selected right element.
            result.append(right[j])
            # Advance the right index.
            j += 1
    # Append the remaining left elements.
    result.extend(left[i:])
    # Append the remaining right elements.
    result.extend(right[j:])
    # Return the merged list.
    return result


# Define the function that reads and sorts the input.
def execute_sort():
    # Read the numbers entered by the user.
    raw = entry_numbers.get().strip()
    # Display a message when the input is empty.
    if not raw:
        messagebox.showwarning("Aviso", "Ingresa números separados por comas.")
        return
    # Convert the input text into a list of integers.
    try:
        numbers = [int(x.strip()) for x in raw.split(",")]
    # Handle invalid numeric input.
    except ValueError:
        messagebox.showerror("Error", "Ingresa únicamente números enteros separados por comas.")
        return
    # Get the selected sorting algorithm.
    method = algorithm_var.get()
    # Store each algorithm function in a dictionary.
    algorithms = {
        "Burbuja": bubble_sort,
        "Quicksort": quick_sort,
        "ShellSort": shell_sort,
        "Radix": radix_sort,
        "Intercalación": intercalation_sort,
        "Mezcla Directa": direct_merge_sort,
        "Mezcla Natural": natural_merge_sort
    }
    # Execute the selected sorting algorithm.
    try:
        sorted_numbers = algorithms[method](numbers)
    # Display errors produced by an algorithm.
    except ValueError as error:
        messagebox.showerror("Error", str(error))
        return
    # Clear the previous output.
    result_list.delete(0, tk.END)
    # Display the original list without numbering.
    result_list.insert(tk.END, f"Lista original: {numbers}")
    # Display the selected algorithm.
    result_list.insert(tk.END, f"Método utilizado: {method}")
    # Display the sorted list without numbering.
    result_list.insert(tk.END, f"Lista ordenada: {sorted_numbers}")


# Define the function that generates random numbers.
def generate_numbers():
    # Generate ten random integers between zero and one hundred.
    numbers = [random.randint(0, 100) for _ in range(10)]
    # Clear the previous input.
    entry_numbers.delete(0, tk.END)
    # Insert the generated numbers separated by commas.
    entry_numbers.insert(0, ", ".join(map(str, numbers)))


# Create the main application window.
root = tk.Tk()
# Set the window title.
root.title("Métodos de Ordenamiento")
# Set the window dimensions.
root.geometry("720x550")
# Set the minimum window dimensions.
root.minsize(600, 480)

# Create the main heading label.
title_label = tk.Label(root, text="MÉTODOS DE ORDENAMIENTO", font=("Arial", 18, "bold"))
# Place the heading in the window.
title_label.pack(pady=15)

# Create a label for the number input.
input_label = tk.Label(root, text="Ingresa números separados por comas:", font=("Arial", 11))
# Place the input label in the window.
input_label.pack()

# Create the input field.
entry_numbers = tk.Entry(root, width=65, font=("Arial", 11))
# Place the input field in the window.
entry_numbers.pack(pady=8)

# Create a variable to store the selected algorithm.
algorithm_var = tk.StringVar(value="Burbuja")
# Create a label for the algorithm selector.
algorithm_label = tk.Label(root, text="Selecciona un método:", font=("Arial", 11))
# Place the algorithm label in the window.
algorithm_label.pack(pady=5)

# Create a dropdown menu with the seven sorting methods.
algorithm_menu = tk.OptionMenu(
    root,
    algorithm_var,
    "Burbuja",
    "Quicksort",
    "ShellSort",
    "Radix",
    "Intercalación",
    "Mezcla Directa",
    "Mezcla Natural"
)
# Set the dropdown menu width.
algorithm_menu.config(width=25, font=("Arial", 10))
# Place the dropdown menu in the window.
algorithm_menu.pack(pady=5)

# Create a frame to organize the buttons.
button_frame = tk.Frame(root)
# Place the button frame in the window.
button_frame.pack(pady=10)

# Create the sorting button.
sort_button = tk.Button(
    button_frame,
    text="Ordenar números",
    command=execute_sort,
    width=18,
    font=("Arial", 10, "bold")
)
# Place the sorting button in the frame.
sort_button.pack(side=tk.LEFT, padx=5)

# Create the random number generation button.
random_button = tk.Button(
    button_frame,
    text="Generar números",
    command=generate_numbers,
    width=18,
    font=("Arial", 10)
)
# Place the random button in the frame.
random_button.pack(side=tk.LEFT, padx=5)

# Create a label for the output section.
output_label = tk.Label(root, text="Resultados:", font=("Arial", 12, "bold"))
# Place the output label in the window.
output_label.pack(pady=5)

# Create a list box to display results without automatic numbering.
result_list = tk.Listbox(root, width=85, height=10, font=("Consolas", 10))
# Place the result list in the window.
result_list.pack(padx=15, pady=5, fill=tk.BOTH, expand=True)

# Start the graphical application event loop.
root.mainloop()
