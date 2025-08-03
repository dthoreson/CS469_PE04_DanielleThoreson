class LinkedListShoppingListManagerClass:
    class Node:
        # This represents a node in a linked list
        def __init__(self, data):
            self.data = data
            self.next = None

    def __init__(self):
        # Initializes the head of the Linked List
        self.head = None

    def insert_item(self, item):
        # Inserts item at the front of a Linked List
        new_node = self.Node(item)
        new_node.next = self.head
        self.head = new_node

    def print_items(self):
        # Prints all items that are in the Linked List
        current = self.head
        print("[", end=" ")
        while current: 
            print(current.data, end=" ")
            current = current.next
        print("]")

    def delete_item(self, item):
        # Deletes an item from the Linked List
        current = self.head
        prev = None
        while current:
            if current.data == item:
                if prev:
                    prev.next = current.next
                else: 
                    self.head = current.next
                return
            prev = current
            current = current.next

    def get_last_item(self):
        # Returns the last item in the Linked List
        current = self.head
        if not current:
            return None
        while current.next:
            current = current.next
        return current.data
    

    def quick_sort_helper(self, head):
        # This performs the quick sort to (recursively) sort the Linked List
        # First checks on the list to see how much items are there; if only the head then return the head
        if head is None or head.next is None:
            return head
        
        # Have our pivot be the head 
        pivot = head

        # This is what I am using to hold the left side list and right side lists
        left_dummy = self.Node(None)
        right_dummy = self.Node(None)
        # These are my two pointers for the lists above
        left_tail = left_dummy
        right_tail = right_dummy

        # Checking from head.next since head is already out pointer 
        current = head.next
        while current:
            # If current item is smaller that pivot, then add it to left list
            if current.data < pivot.data:
                left_tail.next = current
                left_tail = left_tail.next
            # Else, we are adding it to the right list
            else:
                right_tail.next = current
                right_tail = right_tail.next
            # Keep moving through the list
            current = current.next

        # Safety measure to make sure my tail ends are not connected to anything else once process above is complete
        left_tail.next = None
        right_tail.next = None

        # Here is were we have to recursively sort the left and right parts of the list
        sorted_left = self.quick_sort_helper(left_dummy.next)
        sorted_right = self.quick_sort_helper(right_dummy.next)

        # Now all that is left is to combine into one list
        return self.concatenate(sorted_left, pivot, sorted_right)
    

    def quick_sort(self):
        # This sorts the Linked List by calling on the quick sort helper method
        self.head = self.quick_sort_helper(self.head)

    def concatenate(self, left, pivot, right):
        # Concatenates left list to pivot node to right list
        pivot.next = right
        if not left:
            return pivot
        else: 
            current = left
            while current.next:
                current = current.next
            current.next = pivot
            return left