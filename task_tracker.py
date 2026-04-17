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

    # Write into json file
    with open(file, "w") as f:
        json.dump(tasks, f, indent=2)

def update_task(id, description):
    return
    # TODO

def delete_task(id):
    return
    # TODO

def mark_task(new_status, id):
    return
    # either as in progress or done
    # TODO

def list_tasks(option):
    # NOTE - a prettier format is needed

    if option == "all":
        for t in tasks:
            print(f"id: {t["id"]}  |  {t["description"]}  |  status: {t["status"]}")

        # Get all info
        # print(tasks)
    elif option == "done":
        for t in tasks:
            if t["status"] == "done":
               print(f"id: {t["id"]} | description: {t["description"]} | status: {t["status"]}")
    elif option == "in-progress":
         for t in tasks:
            if t["status"] == "in-progress":
               print(f"id: {t["id"]} | description: {t["description"]} | status: {t["status"]}")
    elif option == "todo":
          for t in tasks:
            if t["status"] == "todo":
               print(f"id: {t["id"]} | description: {t["description"]} | status: {t["status"]}")

def menu():
    # Check if input is supplied
    if len(sys.argv) < 2:
        print("Option not specified")
        return

    # Check option selected
    if sys.argv[1] == "add":
        if len(sys.argv) < 3:
            print("Task id not specified")
            return
        
        add_task(sys.argv[2]) # NOTE - check if it takes the entire string
    
    elif sys.argv[1] == "update":
        if len(sys.argv) < 3:
            print("Task id not specified")
            return

        update_task(sys.argv[2],sys.argv[3]) # NOTE - check description is taken 
    elif sys.argv[1] == "delete":
        delete_task(sys.argv[2])
    
    elif sys.argv[1] == "mark-done":
        if len(sys.argv) < 3:
            print("Task id not specified")
            return

        mark_task("done",sys.argv[2]) # NOTE
    
    elif sys.argv[1] == "mark-in-progress":
        if len(sys.argv) < 3:
            print("Task id not specified")
            return
        
        mark_task("in-progress",sys.argv[2]) # NOTE
    
    elif sys.argv[1] == "list":
        if len(sys.argv) > 2:
            list_tasks(sys.argv[2])
        else:
            list_tasks("all")
    else:
        print("Option not available\n")

    # TODO

menu()
