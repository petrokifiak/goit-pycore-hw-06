from constants import Command
from config import MESSAGES
from utils import parse_input
from handlers import execute_command
from models import AddressBook, Record

def main() -> None:
    book = AddressBook()
    print(MESSAGES["welcome"])

    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command in [Command.CLOSE.value, Command.EXIT.value]:
            print(MESSAGES["goodbye"])
            break
        elif command == "":
            continue
        
        result = execute_command(command, args, book)
        print(result)

if __name__ == "__main__":
    main()