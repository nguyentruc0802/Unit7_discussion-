"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Create a shallow copy to avoid mutating the original list
    arr = list(lst)
    n = len(arr)

    # Outer loop for each pass through the list
    for i in range(n):
        # Track if any swaps happen in this pass
        swapped = False

        # Inner loop to compare adjacent elements
        # Last i elements are already sorted
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                # Swap elements if they are out of order
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        # If no elements were swapped, the list is already sorted
        if not swapped:
            break

    return arr


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Base case: a list of 0 or 1 elements is already sorted
    if len(lst) <= 1:
        return list(lst)

    # Find the midpoint to divide the list into halves
    mid = len(lst) // 2

    # Recursively sort the left and right halves
    left_sorted = merge_sort(lst[:mid])
    right_sorted = merge_sort(lst[mid:])

    # Merge the sorted halves together and return
    return merge(left_sorted, right_sorted)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    result = []
    i = j = 0

    # Compare values from both lists and build the sorted result
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Append any remaining values from either the left or right list
    result.extend(left[i:])
    result.extend(right[j:])

    return result


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    print("TODO: Create an unsorted dataset and test both sorting algorithms.")

    dataset1 = [64, 34, 25, 12, 22, 11, 90]
    print(f"Original List:  {dataset1}")
    print(f"Bubble Sorted:  {bubble_sort(dataset1)}")
    print(f"Merge Sorted:   {merge_sort(dataset1)}")

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    print("TODO: Create a second dataset and compare sorting results.")

    dataset2 = [105, -5, 42, 88, 12, 0, 55, 3]
    print(f"Original List:  {dataset2}")
    print(f"Bubble Sorted:  {bubble_sort(dataset2)}")
    print(f"Merge Sorted:   {merge_sort(dataset2)}")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    # Edge Case 1: Empty List
    empty_list = []
    print("\nEdge Case 1: Empty List")
    print(f"Original:       {empty_list}")
    print(f"Bubble Sorted:  {bubble_sort(empty_list)}")
    print(f"Merge Sorted:   {merge_sort(empty_list)}")
    print("Explanation: Both algorithms handle this safely. Bubble Sort skips loops since len=0; Merge Sort triggers its base case immediately.")

    # Edge Case 2: Duplicate Values
    dup_list = [5, 2, 8, 5, 1, 2, 9]
    print("\nEdge Case 2: List with Duplicate Values")
    print(f"Original:       {dup_list}")
    print(f"Bubble Sorted:  {bubble_sort(dup_list)}")
    print(f"Merge Sorted:   {merge_sort(dup_list)}")
    print("Explanation: Both algorithms preserve stable ordering. The elements with identical values remain adjacent and sorted without errors.")

    # Edge Case 3: Reverse-Sorted List
    reverse_list = [50, 40, 30, 20, 10]
    print("\nEdge Case 3: Reverse-Sorted List")
    print(f"Original:       {reverse_list}")
    print(f"Bubble Sorted:  {bubble_sort(reverse_list)}")
    print(f"Merge Sorted:   {merge_sort(reverse_list)}")
    print("Explanation: Bubble Sort hits its worst-case scenario O(n²) here as it requires maximum swaps. Merge Sort maintains its steady O(n log n) breakdown.")



if __name__ == "__main__":
    main()

"""
Results:

=== UNIT 4: BINARY SEARCH TREES ===

=== TREE CONSTRUCTION ===
Inserted values: [50, 30, 70, 20, 40, 60, 80]

=== IN-ORDER TRAVERSAL ===
In-order traversal (sorted): [20, 30, 40, 50, 60, 70, 80]

=== SEARCH TESTS ===
Search for 40 (exists): True
Search for 80 (exists): True
Search for 25 (missing): False
Search for 99 (missing): False

=== EDGE CASES ===
Empty tree traversal: []
Empty tree search for 10: False
After inserting duplicate 50: [20, 30, 40, 50, 60, 70, 80]

=== REAL-WORLD EXAMPLE: STUDENT ID LOOKUP ===
Registered IDs (sorted roster): [1003, 1012, 1027, 1045, 1064, 1089, 1095]
Is Student ID 1027 active? True
Is Student ID 1050 active? False

Process finished with exit code 0

"""
