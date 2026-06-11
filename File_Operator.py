import os
import datetime

class JournalManager:
    def __init__(self):
        self.filename = "journal.txt"

    def add_entry(self):
        entry = input("Enter your journal entry:\n")
        timestamp = datetime.datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
        try:
            with open(self.filename, "a") as file:
                file.write(timestamp + "\n")
                file.write(entry + "\n\n")
            print("Entry added successfully!")
        except PermissionError:
            print("Error: Permission denied. Cannot write to the journal file.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def view_entries(self):
        try:
            with open(self.filename, "r") as file:
                content = file.read()
            if content.strip() == "":
                print("No journal entries found. Start by adding a new entry!")
            else:
                print("\nYour Journal Entries:")
                print("--------------------------------")
                print(content)
        except FileNotFoundError:
            print("Error: The journal file does not exist. Please add a new entry first.")
        except PermissionError:
            print("Error: Permission denied. Cannot read the journal file.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def search_entry(self):
        keyword = input("Enter a keyword or date to search: ")
        try:
            with open(self.filename, "r") as file:
                content = file.read()

            entries = content.strip().split("\n\n")
            matches = []

            for entry in entries:
                if keyword.lower() in entry.lower():
                    matches.append(entry)

            if matches:
                print("\nMatching Entries:")
                print("--------------------------------")
                for match in matches:
                    print(match)
                    print()
            else:
                print(f"No entries were found for the keyword: {keyword}.")

        except FileNotFoundError:
            print("Error: The journal file does not exist. Please add a new entry first.")
        except PermissionError:
            print("Error: Permission denied. Cannot read the journal file.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def delete_entries(self):
        confirm = input("Are you sure you want to delete all entries? (yes/no): ")
        if confirm.lower() == "yes":
            try:
                os.remove(self.filename)
                print("All journal entries have been deleted.")
            except FileNotFoundError:
                print("No journal entries to delete.")
            except PermissionError:
                print("Error: Permission denied. Cannot delete the journal file.")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")
        else:
            print("Delete cancelled.")


def main():
    journal = JournalManager()

    while True:
        print("\nWelcome to Personal Journal Manager!")
        print("Please select an option:\n")
        print("1. Add a New Entry")
        print("2. View All Entries")
        print("3. Search for an Entry")
        print("4. Delete All Entries")
        print("5. Exit")

        choice = input("\nUser Input:\n")

        if choice == "1":
            journal.add_entry()
        elif choice == "2":
            journal.view_entries()
        elif choice == "3":
            journal.search_entry()
        elif choice == "4":
            journal.delete_entries()
        elif choice == "5":
            print("Thank you for using Personal Journal Manager. Goodbye!")
            break
        else:
            print("Invalid option. Please select a valid option from the menu.")


main()