#!/usr/bin/env python3
"""
Simple Note Taking Program
---------------------------
A command-line app for creating, viewing, searching, and deleting notes.
Notes are saved to a local JSON file so they persist between runs.
"""

import json
import os
import sys
from datetime import datetime

NOTES_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "notes.json")


def load_notes():
    if not os.path.exists(NOTES_FILE):
        return []
    try:
        with open(NOTES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []


def save_notes(notes):
    with open(NOTES_FILE, "w", encoding="utf-8") as f:
        json.dump(notes, f, indent=2)


def next_id(notes):
    return (max((n["id"] for n in notes), default=0)) + 1


def add_note(notes):
    title = input("Title: ").strip()
    print("Content (finish with an empty line):")
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)
    content = "\n".join(lines)

    note = {
        "id": next_id(notes),
        "title": title or "(untitled)",
        "content": content,
        "created": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    notes.append(note)
    save_notes(notes)
    print(f"\n✔ Note #{note['id']} saved.\n")


def list_notes(notes):
    if not notes:
        print("\nNo notes yet.\n")
        return
    print("\n--- Notes ---")
    for n in notes:
        preview = n["content"].splitlines()[0] if n["content"] else ""
        preview = (preview[:50] + "...") if len(preview) > 50 else preview
        print(f"[{n['id']}] {n['title']}  ({n['created']})")
        if preview:
            print(f"     {preview}")
    print()


def view_note(notes):
    try:
        note_id = int(input("Note ID to view: ").strip())
    except ValueError:
        print("Invalid ID.\n")
        return
    note = next((n for n in notes if n["id"] == note_id), None)
    if not note:
        print("Note not found.\n")
        return
    print(f"\n=== [{note['id']}] {note['title']} ===")
    print(f"Created: {note['created']}\n")
    print(note["content"] or "(empty)")
    print()


def delete_note(notes):
    try:
        note_id = int(input("Note ID to delete: ").strip())
    except ValueError:
        print("Invalid ID.\n")
        return
    for i, n in enumerate(notes):
        if n["id"] == note_id:
            confirm = input(f"Delete '{n['title']}'? (y/n): ").strip().lower()
            if confirm == "y":
                notes.pop(i)
                save_notes(notes)
                print("✔ Deleted.\n")
            else:
                print("Cancelled.\n")
            return
    print("Note not found.\n")


def search_notes(notes):
    query = input("Search term: ").strip().lower()
    results = [
        n for n in notes
        if query in n["title"].lower() or query in n["content"].lower()
    ]
    if not results:
        print("No matches found.\n")
        return
    print(f"\n--- {len(results)} match(es) ---")
    for n in results:
        print(f"[{n['id']}] {n['title']}  ({n['created']})")
    print()


def edit_note(notes):
    try:
        note_id = int(input("Note ID to edit: ").strip())
    except ValueError:
        print("Invalid ID.\n")
        return
    note = next((n for n in notes if n["id"] == note_id), None)
    if not note:
        print("Note not found.\n")
        return

    print(f"Current title: {note['title']}")
    new_title = input("New title (leave blank to keep): ").strip()
    if new_title:
        note["title"] = new_title

    print("Current content:")
    print(note["content"])
    print("\nEnter new content (finish with an empty line), or leave blank to keep:")
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)
    if lines:
        note["content"] = "\n".join(lines)

    save_notes(notes)
    print("✔ Note updated.\n")


def print_menu():
    print("""
==== NOTES MENU ====
1. Add note
2. List notes
3. View note
4. Edit note
5. Search notes
6. Delete note
7. Quit
=====================""")


def main():
    notes = load_notes()
    print("Welcome to Notes! Your notes are saved in notes.json")

    actions = {
        "1": add_note,
        "2": list_notes,
        "3": view_note,
        "4": edit_note,
        "5": search_notes,
        "6": delete_note,
    }

    while True:
        print_menu()
        choice = input("Choose an option: ").strip()
        if choice == "7":
            print("Goodbye!")
            sys.exit(0)
        action = actions.get(choice)
        if action:
            action(notes)
        else:
            print("Invalid choice, try again.\n")


if __name__ == "__main__":
    main()