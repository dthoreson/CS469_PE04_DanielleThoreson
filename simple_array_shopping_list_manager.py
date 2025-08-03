class SimpleArrayShoppingListManagerClass:
    def __init__(self):
        # Start with empty list to store shopping items
        self.items = []

    def insert_item(self, item):
        # Insert item at the front of the list
        self.items.insert(0, item)

    def print_items(self):
        # Print all items that are in the list
        print("[", end=" ")
        for item in self.items:
            # This helps us match formatting of instruction snippet print results
            print("'" + item + "',", end=" ")
        print("]")

    # Kept this method here to help shopping_list1 run smooth
    def delete_item(self, item):
        # Delete an item that is in the list
        if item in self.items:
            self.items.remove(item)

    # Kept this method here to help shopping_list1 run smooth
    def get_last_item(self):
        # Return the last item that is in the list
        if self.items:
            return self.items[-1]
        return None
    
    # Referencing HOS04A code for this method
    def quick_sort_helper(self, arr, left=0, right=None):
        # This is the method/function that performs the quicksort (recursively) after taking in the array
        if right is None:
            right = len(arr) - 1

        if left < right:
            pivot_index = self.partition(arr, left, right)
            self.quick_sort_helper(arr, left, pivot_index - 1)
            self.quick_sort_helper(arr, pivot_index + 1, right)

        return arr
    
    # Referencing HOS04A code for this method
    def partition(self, arr, left, right):
        # Partition function for the quick_sort_helper method
        pivot = left
        index = pivot + 1 

        for i in range(index, right + 1):
            if arr[i] < arr[pivot]:
                arr[i], arr[index - 1] = arr[index - 1], arr[i]
                index += 1

            arr[pivot], arr[index - 1] = arr[index - 1], arr[pivot]
            return index - 1
        
    def quick_sort(self):
        # What calls upon the quick_sort_helper method and updates the items list  w/ newly sorted result
        self.items = self.quick_sort_helper(self.items)