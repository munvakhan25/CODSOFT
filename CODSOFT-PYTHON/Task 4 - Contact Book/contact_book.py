import json
import os
from pathlib import Path
from typing import Dict, List, Optional
DATA_FILE = Path(os.environ.get("CONTACT_BOOK_DATA_FILE", Path(__file__).parent / "contact_book_data.json"))
class Contact:
    """Single contact entity."""
    def __init__(self, contact_id: int, name: str, phone: str,
                 email: str = "", address: str = "") -> None:
        self.id = contact_id
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address
    def to_dict(self) -> Dict:
        return {
            "id": self.id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "address": self.address,
        }
    @staticmethod
    def from_dict(data: Dict) -> "Contact":
        return Contact(
            contact_id=data["id"],
            name=data.get("name", ""),
            phone=data.get("phone", ""),
            email=data.get("email", ""),
            address=data.get("address", ""),
        )
class ContactBook:
    """Main contact book handling all operations."""
    def __init__(self) -> None:
        self.contacts: Dict[int, Contact] = {}
        self._next_id: int = 1
        self.load()
    def load(self) -> None:
        if not DATA_FILE.exists():
            return
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                raw = json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return
        contacts_list = raw.get("contacts", [])
        self._next_id = raw.get("next_id", 1)
        for item in contacts_list:
            c = Contact.from_dict(item)
            self.contacts[c.id] = c
    def save(self) -> None:
        data = {
            "next_id": self._next_id,
            "contacts": [c.to_dict() for c in self.contacts.values()],
        }
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
    def add_contact(self, name: str, phone: str,
                    email: str = "", address: str = "") -> Contact:
        contact = Contact(
            contact_id=self._next_id,
            name=name,
            phone=phone,
            email=email,
            address=address,
        )
        self.contacts[contact.id] = contact
        self._next_id += 1
        self.save()
        return contact
    def list_contacts(self) -> List[Contact]:
        return sorted(self.contacts.values(), key=lambda c: c.name.lower())
    def get_contact(self, contact_id: int) -> Optional[Contact]:
        return self.contacts.get(contact_id)
    def delete_contact(self, contact_id: int) -> bool:
        if contact_id in self.contacts:
            del self.contacts[contact_id]
            self.save()
            return True
        return False
    def update_contact(
        self,
        contact_id: int,
        name: Optional[str] = None,
        phone: Optional[str] = None,
        email: Optional[str] = None,
        address: Optional[str] = None,
    ) -> bool:
        contact = self.contacts.get(contact_id)
        if not contact:
            return False
        if name:
            contact.name = name
        if phone:
            contact.phone = phone
            if email is not None:
                contact.email = email
            if address is not None:
                contact.address = address

        self.save()
        return True
    def search(self, query: str) -> List[Contact]:
        q = query.lower()
        results: List[Contact] = []
        for c in self.contacts.values():
            if q in c.name.lower() or q in c.phone:
                results.append(c)
        return results
def print_header(title: str) -> None:
    print("\n" + "=" * 40)
    print(title)
    print("=" * 40)
def prompt_non_empty(label: str) -> str:
    while True:
        value = input(label).strip()
        if value:
            return value
        print("This field cannot be empty. Please enter a value.")
def handle_add(book: ContactBook) -> None:
    print_header("Add New Contact")
    name = prompt_non_empty("Name        : ")
    phone = prompt_non_empty("Phone Number: ")
    email = input("Email (optional)  : ").strip()
    address = input("Address (optional): ").strip()
    contact = book.add_contact(name=name, phone=phone, email=email, address=address)
    print(f"\nContact created with ID: {contact.id}")
def handle_list(book: ContactBook) -> None:
    print_header("All Contacts")
    contacts = book.list_contacts()
    if not contacts:
        print("No contacts available yet.")
        return
    for c in contacts:
        print(f"[{c.id}] {c.name}  |  {c.phone}")
def handle_search(book: ContactBook) -> None:
    print_header("Search Contact")
    query = input("Enter name or phone to search: ").strip()
    if not query:
        print("Search query cannot be empty.")
        return
    results = book.search(query)
    if not results:
        print("No matching contacts found.")
        return
    print(f"\nFound {len(results)} result(s):\n")
    for c in results:
        print(f"ID      : {c.id}")
        print(f"Name    : {c.name}")
        print(f"Phone   : {c.phone}")
        print(f"Email   : {c.email or '-'}")
        print(f"Address : {c.address or '-'}")
        print("-" * 30)
def handle_update(book: ContactBook) -> None:
    print_header("Update Contact")
    try:
        cid = int(input("Enter Contact ID to update: ").strip())
    except ValueError:
        print("Invalid ID.")
        return
    contact = book.get_contact(cid)
    if not contact:
        print("No contact found with that ID.")
        return
    print("\nLeave field blank to keep the current value.\n")
    print(f"Current Name    : {contact.name}")
    new_name = input("New Name        : ").strip()

    print(f"Current Phone   : {contact.phone}")
    new_phone = input("New Phone       : ").strip()

    print(f"Current Email   : {contact.email or '-'}")
    new_email = input("New Email       : ").strip()

    print(f"Current Address : {contact.address or '-'}")
    new_address = input("New Address     : ").strip()
    updated = book.update_contact(
        contact_id=cid,
        name=new_name or None,
        phone=new_phone or None,
        email=new_email or None,
        address=new_address or None,
    )
    if updated:
        print("\nContact updated.")
    else:
        print("\nUpdate failed.")
def handle_delete(book: ContactBook) -> None:
    print_header("Delete Contact")
    try:
        cid = int(input("Enter Contact ID to delete: ").strip())
    except ValueError:
        print("Invalid ID.")
        return
    contact = book.get_contact(cid)
    if not contact:
        print("No contact found with that ID.")
        return
    confirm = input(
        f"Are you sure you want to remove '{contact.name}' (y/n)? "
    ).strip().lower()

    if confirm == "y":
        if book.delete_contact(cid):
            print("Contact deleted.")
        else:
            print("Delete failed.")
    else:
        print("Delete cancelled.")
def show_menu() -> None:
    print("\n" + "-" * 40)
    print("Contact Book")
    print("-" * 40)
    print("1. Add Contact")
    print("2. View Contact List")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("0. Exit")
    print("-" * 40)
def main() -> None:
    book = ContactBook()
    while True:
        show_menu()
        choice = input("Choose option: ").strip()
        if choice == "1":
            handle_add(book)
        elif choice == "2":
            handle_list(book)
        elif choice == "3":
            handle_search(book)
        elif choice == "4":
            handle_update(book)
        elif choice == "5":
            handle_delete(book)
        elif choice == "0":
            print("\nExiting Contact Book. Bye.")
            break
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()