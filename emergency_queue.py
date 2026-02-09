class Patient:
  p1 = Patient("Riley", 2)
print(p1.name)       # Riley
print(p1.urgency)    # 2



class MinHeap:
   heap = MinHeap()
heap.insert(Patient("Jordan", 3))
heap.insert(Patient("Taylor", 1))
heap.insert(Patient("Avery", 5))
heap.print_heap()
'''
Current Queue:
- Taylor (1)
- Jordan (3)
- Avery (5)
next_up = heap.peek()
print(next_up.name, next_up.urgency) # Taylor, 1 




# Test your MinHeap class here including edge cases
