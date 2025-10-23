"""
Task 4: Console assistant bot (CLI)
Commands (case-insensitive):
  - hello -> prints 'How can I help you?'
  - add <name> <phone> -> add a contact
  - change <name> <new_phone> -> update contact
  - phone <name> -> show phone
  - all -> list all contacts
  - close | exit -> quit

All I/O happens in main(). Command logic is encapsulated in functions.
"""
from __future__ import annotations
from typing import Dict, Tuple

Contacts = Dict[str, str]

def parse_input(user_input: str) -> Tuple[str, ...]:
    if not user_input.strip():
        return ("",)
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return (cmd, *args)

def add_contact(args: list[str], contacts: Contacts) -> str:
    if len(args) != 2:
        return "Invalid command. Usage: add <name> <phone>"
    name, phone = args
    contacts[name] = phone
    return "Contact added."

def change_contact(args: list[str], contacts: Contacts) -> str:
    if len(args) != 2:
        return "Invalid command. Usage: change <name> <new_phone>"
    name, phone = args
    if name not in contacts:
        return "Contact not found."
    contacts[name] = phone
    return "Contact updated."

def show_phone(args: list[str], contacts: Contacts) -> str:
    if len(args) != 1:
        return "Invalid command. Usage: phone <name>"
    name = args[0]
    if name not in contacts:
        return "Contact not found."
    return contacts[name]

def show_all(contacts: Contacts) -> str:
    if not contacts:
        return "No contacts saved."
    lines = [f"{name}: {phone}" for name, phone in contacts.items()]
    return "\n".join(lines)

def main() -> None:
    contacts: Contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        parsed = list(parse_input(user_input))
        if not parsed or parsed[0] == "":
            print("Invalid command.")
            continue

        command, *args = parsed

        if command in ("close", "exit"):
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()