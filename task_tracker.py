#!/usr/bin/env python3

import os
import datetime
import sys
import json

# Stores the tasks in ~/.task-cli/
BASE_DIR = os.path.expanduser("~/.task-cli")
os.makedirs(BASE_DIR, exist_ok=True)

file = os.path.join(BASE_DIR, "tasks.json")

# Open the json
if not os.path.exists(file):
    tasks = []

else:
    with open(file,"r") as f:
        tasks = json.load(f)

def update_file():
   # Write into json file
    with open(file, "w") as f:
        json.dump(tasks, f, indent=2)

def get_next_id():
    if not tasks:
        return 1
    return max(t["id"] for t in tasks) + 1

def add_task(description):
    # Get current time
    time = datetime.datetime.now().isoformat()
    id = get_next_id()

    # Add details for the new task
    new_task = {
        "id": id,
        "description": description,
        "status": "todo",
        "createdAt": time,
        "updatedAt": time
    }
    
    # Add the new task
    tasks.append(new_task)

    print(f"Task added successfully (ID: {id})")

    update_file()

def update_task(target_id, description):
    target_id = int(target_id)

    for t in tasks:
        if t["id"] == target_id:
            t["description"] = description
            t["updatedAt"] = datetime.datetime.now().isoformat()

    update_file()

def delete_task(target_id):
    target_id = int(target_id)

    for i,t in enumerate(tasks):
        if t["id"] == target_id:
            tasks.pop(i)
            break

    update_file()

def mark_task(new_status, target_id):
    target_id = int(target_id)

    for t in tasks:
        if t["id"] == target_id:
            t["status"] = new_status
            t["updatedAt"] = datetime.datetime.now().isoformat()

    update_file()

def list_tasks(option):
    if option == "all":
        for t in tasks:
            print(f"id: {t['id']}  |  {t['description']}  |  status: {t['status']}")

        # Get all info
        # print(tasks)
    elif option == "done":
        for t in tasks:
            if t["status"] == "done":
               print(f"id: {t['id']} | description: {t['description']} | status: {t['status']}")
    elif option == "in-progress":
         for t in tasks:
            if t["status"] == "in-progress":
               print(f"id: {t['id']} | description: {t['description']} | status: {t['status']}")
    elif option == "todo":
          for t in tasks:
            if t["status"] == "todo":
               print(f"id: {t['id']} | description: {t['description']} | status: {t['status']}")

def help():
    print("""
task-cli add <desc>
task-cli update <id> <desc>
task-cli delete <id>
task-cli mark-done <id>
task-cli mark-in-progress <id>
task-cli list [all|done|todo|in-progress]
""")

def menu():
    # Check if input is supplied
    if len(sys.argv) < 2:
        print("Option not specified")
        return

    # Check option selected
    if sys.argv[1] == "add":
        if len(sys.argv) < 3:
            print("Task description not specified")
            return
        
        add_task(sys.argv[2]) 
    
    elif sys.argv[1] == "update":
        if len(sys.argv) < 3:
            print("Task id not specified")
            return

        update_task(sys.argv[2],sys.argv[3]) 
    elif sys.argv[1] == "delete": 
        if len(sys.argv) < 3:
            print("Task id not specified")
            return
        
        delete_task(sys.argv[2])
    
    elif sys.argv[1] == "mark-done":
        if len(sys.argv) < 3:
            print("Task id not specified")
            return

        mark_task("done",sys.argv[2]) 
    
    elif sys.argv[1] == "mark-in-progress":
        if len(sys.argv) < 3:
            print("Task id not specified")
            return
        
        mark_task("in-progress",sys.argv[2]) 
    
    elif sys.argv[1] == "list":
        if len(sys.argv) > 2:
            list_tasks(sys.argv[2])
        else:
            list_tasks("all")
    elif sys.argv[1] in ["help", "--help", "-h"]:
        help()
    else:
        print("Option not available\n")

menu()
