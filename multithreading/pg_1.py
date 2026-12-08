import threading

def print_numbers():
    for number in range(1, 4):
        print(number)

def print_letters():
    for letter in "ABC":
        print(letter)

# Create two threads
t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_letters)

# Start both before waiting for either one
t1.start()
t2.start()

# Wait for both threads to finish
t1.join()
t2.join()

print("Both threads finished.")