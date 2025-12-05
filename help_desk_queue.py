# Import the Node class you created in node.py
from node import Node

# Implement your Queue class here
class Queue:
    # Delete the following line and implement your Queue class
    def __init__(self) -> None:
        self.front: Optional[Node] = None
        self.rear: Optional[Node] = None

    def enqueue(self, value: Any) -> None:
        node = Node(value)
        if not self.front:  
            self.front = node
            self.rear = node
        else:
            assert self.rear is not None
            self.rear.next = node
            self.rear = node

    def dequeue(self) -> Optional[Any]:
        if not self.front:
            return None
        node = self.front
        self.front = node.next
        if self.front is None:
            self.rear = None
        node.next = None  
        return node.value

    def peek(self) -> Optional[Any]:
        return None if self.front is None else self.front.value

    def is_empty(self) -> bool:
        return self.front is None

    def to_list(self) -> list:
        out = []
        cur = self.front
        while cur:
            out.append(cur.value)
            cur = cur.next
        return out

    def print_queue(self) -> None:
        items = self.to_list()
        if not items:
            print("(no waiting customers)")
            return
        for v in items:
            print(f"- {v}")

    


def run_help_desk():
    # Create an instance of the Queue class
     queue = Queue()
    menu = """--- Help Desk Ticketing System ---
1. Add customer
2. Help next customer
3. View next customer
4. View all waiting customers
5. Exit
Select an option: """

    while True:
        print("\n--- Help Desk Ticketing System ---")
        print("1. Add customer")
        print("2. Help next customer")
        print("3. View next customer")
        print("4. View all waiting customers")
        print("5. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            name = input("Enter customer name: ")
            # Add the customer to the queue
            if not name:
                print("Empty name not allowed.\n")
                continue
            queue.enqueue(name)
            print(f"{name} added to the queue.\n")
        elif choice == "2":
            
            print(f"{name} added to the queue.")
        elif choice == "2":
            # Help the next customer in the queue and return message that they were helped
            helped = queue.dequeue()
            if helped is None:
                print("No customers to help.\n")
            else:
                print(f"Helped: {helped}\n")


        elif choice == "3":
            # Peek at the next customer in the queue and return their name
            nxt = queue.peek()
            if nxt is None:
                print("No customers in queue.\n")
            else:
                print(f"Next customer: {nxt}\n")


        elif choice == "4":
            # Print all customers in the queue
            print("Waiting customers:")
            queue.print_queue()
            print()
            

        elif choice == "5":
            print("Exiting Help Desk System.")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    run_help_desk()
