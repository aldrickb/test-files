import os
import random
import string

def generate_random_data(size_in_bytes):
    # Define possible characters to include in the file
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Generate random data of the specified size
    data = ''.join(random.choice(characters) for _ in range(size_in_bytes))
    
    return data

def create_random_file(file_path, size_in_mb):
    # Convert MB to bytes
    size_in_bytes = size_in_mb * 1024 * 1024
    
    # Generate random data
    random_data = generate_random_data(size_in_bytes)
    
    # Write the random data to a file
    with open(file_path, 'w') as file:
        file.write(random_data)

# Specify the desired size in MB and the output file path
file_size_mb = 100
output_file_path = 'random_100mb.txt'

# Create the file
create_random_file(output_file_path, file_size_mb)

print(f"File '{output_file_path}' created successfully with {file_size_mb} MB of random data.")