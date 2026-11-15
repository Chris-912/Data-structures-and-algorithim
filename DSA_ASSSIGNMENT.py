2. //Circular Queue Implementation in Python// # type: ignore

class CircularQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = self.rear = -1

    def is_empty(self):
        return self.front == -1

    def is_full(self):
        return (self.rear + 1) % self.capacity == self.front

    def enqueue(self, item):
        if self.is_full():
            print("Queue Overflow! Cannot enqueue.")
            return
        if self.is_empty():
            self.front = self.rear = 0
        else:
            self.rear = (self.rear + 1) % self.capacity
        self.queue[self.rear] = item
        print(f"Enqueued: {item}")

    def dequeue(self):
        if self.is_empty():
            print("Queue Underflow! Cannot dequeue.")
            return None
        item = self.queue[self.front]
        if self.front == self.rear:
            # Queue becomes empty after this dequeue
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity
        print(f"Dequeued: {item}")
        return item

4. Recursive Program

a. // Sum of first N natural numbers //
 
def sum_natural(n):
  if n <= 1:
    return n
  return n + sum_natural(n - 1)

b. // Factorial of a number//
 
def factorial(n):
  if n == 0 or n == 1:
    return 1
  return n * factorial(n - 1)

c. // Nth term of a Fibonacci series//
 
def fibonacci_nth(n):
  if n <= 0:
    return 0
  elif n == 1:
    return 1
  return fibonacci_nth(n - 1) + fibonacci_nth(n - 2)

d.// Generate N terms of a Fibonacci series//

def generate_fibonacci(n, list_fib=None):
  if list_fib is None:
    list_fib = []
  if n <= 0:
    return list_fib
  if len(list_fib) < 2:
    list_fib.append(0 if len(list_fib) == 0 else 1)
  else:
    list_fib.append(list_fib[-1] + list_fib[-2])
  return generate_fibonacci(n - 1, list_fib)

5. //Queue Program (enqueue and dequeue)//

class Queue:

  def __init__(self):
    self.items = []

  def is_empty(self):
    return len(self.items) == 0

  def enqueue(self, item):
    self.items.append(item)
    print(f"Inserted: {item}")

  def dequeue(self):
    if self.is_empty():
      print("Queue is empty (Underflow)")
      return None
    removed = self.items.pop(0)
    print(f"Removed: {removed}")
    return removed

  def display(self):
    print("Queue:", self.items)


# Testing the Queue
q = Queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.dequeue()
q.display()


6. //Sparse Matrix Representation Using Arrays// # type: ignore
 
 
def represent_sparse_matrix(matrix):
  sparse_representation = []
  rows = len(matrix)
  cols = len(matrix[0])

  # First row stores dimensions and total non-zero count
  non_zero_count = sum(
      1 for r in range(rows) for c in range(cols) if matrix[r][c] != 0
  )
  sparse_representation.append([rows, cols, non_zero_count])

  for r in range(rows):
    for c in range(cols):
      if matrix[r][c] != 0:
        sparse_representation.append([r, c, matrix[r][c]])

  return sparse_representation

# Example Matrix
matrix = [[0, 0, 3], [0, 5, 0], [0, 0, 0]]
print(represent_sparse_matrix(matrix))
# Output format: [[Rows, Cols, Non-Zero Count], [Row, Col, Val], ...]