import pandas as pd
import os
from dotenv import load_dotenv


if __name__ == "__main__":
    load_dotenv()
    user_name = os.getenv("user_name")
    password = os.getenv("password")
    print(f"user_name: {user_name}, password: {password}")