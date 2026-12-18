from dataclasses import dataclass


@dataclass
class Process:
    process_id: int
    execution_time: int  # in ms


class CircularProcessQueue:
    def __init__(self, capacity: int = 5):
        if capacity <= 0:
            raise ValueError("Capacity must be greater than 0.")
        self.capacity = capacity
        self.queue: list[Process | None] = [None] * capacity
        self.front = -1
        self.rear = -1
        self.count = 0

    def is_empty(self) -> bool:
        return self.count == 0

    def is_full(self) -> bool:
        return self.count == self.capacity

    # 1. Insert a process into the circular queue
    def enqueue(self, process_id: int, execution_time: int) -> bool:
        if self.is_full():
            print(f"Queue Overflow! Cannot insert Process ID {process_id}.")
            return False

        if self.is_empty():
            self.front = 0

        self.rear = (self.rear + 1) % self.capacity
        self.queue[self.rear] = Process(process_id, execution_time)
        self.count += 1
        print(f"Inserted Process [ID: {process_id}, Time: {execution_time} ms]")
        return True

    # 2. Remove a process from the front for execution
    def dequeue(self) -> Process | None:
        if self.is_empty():
            print("Queue Underflow! No processes to execute.")
            return None

        process = self.queue[self.front]
        self.queue[self.front] = None

        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity

        self.count -= 1
        print(f"Executing & Removing Process [ID: {process.process_id}, Time: {process.execution_time} ms]")
        return process

    # 3. Display the execution sequence
    def display_execution_sequence(self) -> None:
        if self.is_empty():
            print("Queue is empty. No execution sequence to display.")
            return

        items = []
        idx = self.front
        for _ in range(self.count):
            proc = self.queue[idx]
            items.append(f"[ID: {proc.process_id} | Time: {proc.execution_time} ms]")
            idx = (idx + 1) % self.capacity

        print("Execution Sequence (Front -> Rear):")
        print(" -> ".join(items))

    # 4. Search for a particular process by ID
    def search_by_id(self, target_id: int) -> tuple[int, Process] | None:
        if self.is_empty():
            print("Queue is empty.")
            return None

        idx = self.front
        for position in range(self.count):
            proc = self.queue[idx]
            if proc is not None and proc.process_id == target_id:
                print(
                    f"Found at position {position + 1}: "
                    f"[ID: {proc.process_id}, Time: {proc.execution_time} ms]"
                )
                return position + 1, proc
            idx = (idx + 1) % self.capacity

        print(f"Process with ID {target_id} not found.")
        return None

    # 5. Search the process requiring the highest execution time
    def find_highest_execution_time(self) -> Process | None:
        if self.is_empty():
            print("Queue is empty.")
            return None

        idx = self.front
        max_proc = self.queue[idx]

        for _ in range(1, self.count):
            idx = (idx + 1) % self.capacity
            proc = self.queue[idx]
            if proc is not None and proc.execution_time > max_proc.execution_time:
                max_proc = proc

        print(
            f"Highest Execution Time Process: "
            f"[ID: {max_proc.process_id}, Time: {max_proc.execution_time} ms]"
        )
        return max_proc

    # 6. Display total number of processes currently waiting
    def display_waiting_count(self) -> int:
        print(f"Total processes waiting in queue: {self.count}")
        return self.count


def menu() -> None:
    scheduler = CircularProcessQueue(capacity=5)

    while True:
        print("\n--- CPU Scheduling (Circular Queue in Python) ---")
        print("1. Insert process")
        print("2. Execute (remove) front process")
        print("3. Display execution sequence")
        print("4. Search process by ID")
        print("5. Search process with highest execution time")
        print("6. Display total waiting processes")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            try:
                pid = int(input("Enter Process ID: "))
                exec_time = int(input("Enter Execution Time (ms): "))
                if exec_time < 0:
                    print("Execution time must be non-negative.")
                    continue
                scheduler.enqueue(pid, exec_time)
            except ValueError:
                print("Please enter valid integers.")
        elif choice == "2":
            scheduler.dequeue()
        elif choice == "3":
            scheduler.display_execution_sequence()
        elif choice == "4":
            try:
                pid = int(input("Enter Process ID to search: "))
                scheduler.search_by_id(pid)
            except ValueError:
                print("Please enter a valid integer ID.")
        elif choice == "5":
            scheduler.find_highest_execution_time()
        elif choice == "6":
            scheduler.display_waiting_count()
        elif choice == "7":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    menu()