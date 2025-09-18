import os

from dotenv import load_dotenv

load_dotenv()

admins = os.getenv("ADMINS_ID")  # "123456789,987654321,111222333"
print(admins)
admins_list = [int(x) for x in admins.split(",")]


# bot token
TOKEN=os.getenv('TOKEN')

# db config
DB_NAME = os.getenv("DB_NAME")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_USER = os.getenv("DB_USER")

