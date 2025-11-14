import math
import hashlib

def calculate_hack_time(password, guesses_per_second, charset_size):
    password_length = len(password)
    total_combinations = math.pow(charset_size, password_length)
    total_seconds = total_combinations / guesses_per_second

   
    days, remainder = divmod(total_seconds, 86400)
    hours, remainder = divmod(remainder, 3600)
    minutes, seconds = divmod(remainder, 60)
    
    return f"{int(days)} days, {int(hours)} hours, {int(minutes)} minutes, {int(seconds)} seconds"

def generate_hash(password):
    hash_object = hashlib.sha256(password.encode())
    return hash_object.hexdigest()


guesses_per_second = 1e9  # Modern GPU speed (1 billion guesses per second)
charset_size = 94        


password = input("Enter your password: ")


hack_time = calculate_hack_time(password, guesses_per_second, charset_size)
print(f"Estimated time to brute-force your password: {hack_time}")

password_hash = generate_hash(password)
print(f"SHA-256 hash of your password: {password_hash}")
