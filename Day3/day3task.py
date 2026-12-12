#Task-2
#update ATM -pin exampl
# #create a pin_history.log file-append mode
#to track all user entries-validpin/invalidppin/pinblocked  into pin_history.log
#file
import time
time.ctime()

pin_history_file = "pin_history.log"

def log_pin_attempt(status):
    with open(pin_history_file, "a") as f:
        f.write(f"{time.ctime()} - {status}\n") 

def check_pin(pin):
    correct_pin = "1234"
    if pin == correct_pin:
        log_pin_attempt("validpin")
        return True
    else:
        log_pin_attempt("invalidpin")
        return False

def block_pin():
    log_pin_attempt("pinblocked")
    print("Your PIN has been blocked.")

def main():
    attempts = 0
    while attempts < 3:
        pin = input("Enter your PIN: ")
        if check_pin(pin):
            print("PIN accepted.")
            return
        else:
            attempts += 1
            print("Invalid PIN.")
    block_pin()

if __name__ == "__main__":
    main()

