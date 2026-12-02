import bcrypt

password = "admin123"
hash_str = "$2b$12$LJ3m4ys3Lg5GxYQHKi1JYOYz0OGJHGqPxF9X1V7YFPvNdJXkFq3vy"

result = bcrypt.checkpw(password.encode('utf-8'), hash_str.encode('utf-8'))
print(f"Match: {result}")
