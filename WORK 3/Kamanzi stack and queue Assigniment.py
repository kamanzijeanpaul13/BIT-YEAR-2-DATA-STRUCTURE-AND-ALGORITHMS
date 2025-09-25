 print("--- Stack Questions ---")

# Practical (Rwanda): In Canvas, push ["Lesson1", "Lesson2", "Lesson3"]. Undo 2. Which remains?
stack = []
stack.append("Lesson1")
stack.append("Lesson2")
stack.append("Lesson3")
stack.pop()  # undo 1
stack.pop()  # undo 2
print("Remaining after 2 undos:", stack)

# Practical (Rwanda): MoMo pushes ["PIN", "Amount", "Confirm"]. Undo 1. Which remains?
stack = []
stack.append("PIN")
stack.append("Amount")
stack.append("Confirm")
stack.pop()  # undo 1
print("Remaining after undo:", stack)

# Challenge: Push ["A", "B", "C", "D"], pop 2, push "E". Show top.
stack = []
stack.append("A")
stack.append("B")
stack.append("C")
stack.append("D")
stack.pop()  # pop D
stack.pop()  # pop C
stack.append("E")
print("Top of stack:", stack[-1])

# Reflection: Why stack preserves last actions correctly?
print("Reflection: Stack works on LIFO principle, so it always undoes or removes the most recent action first, just like an undo button.")

print("\n--- Queue Questions ---")

# Practical (Rwanda): At BK ATM, 9 clients queue. After 5 served, who is in front?
queue = []
for i in range(1, 10):
    queue.append("C" + str(i))
for i in range(5):
    queue.pop(0)
print("Client in front after 5 served:", queue[0])

# Practical (Rwanda): At RSSB, 4 clients queue. Who is last?
queue = []
for i in range(1, 5):
    queue.append("C" + str(i))
print("Last client:", queue[-1])

# Challenge: Queue vs stack for hospital check-in. Which is right?
print("Hospital check-in should use a Queue (FIFO) because first patient to arrive should be served first.")

# Reflection: Why FIFO fits healthcare services
print("Reflection: FIFO ensures patients are handled in the order they arrive to prevents late arrivals from skipping ahead of those who have waited longer.")