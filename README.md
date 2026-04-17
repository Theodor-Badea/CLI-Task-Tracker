# CLI Task Tracker

CLI tool to act as a TO-DO list 

Part of the BackEnd roadmap, https://roadmap.sh/projects/task-tracker

# Usage
### Adding a new task
```
task-cli add "Buy groceries"
```

### Updating and deleting tasks
```
task-cli update 1 "Buy groceries and cook dinner"
task-cli delete 1
```

### Marking a task as in progress or done
```
task-cli mark-in-progress 1
task-cli mark-done 1
```

### Listing all tasks
```
task-cli list
```

### Listing tasks by status
```
task-cli list done
task-cli list todo
task-cli list in-progress
```

### Help
```
task-cli help
```

# Install 
```
git clone https://github.com/Theodor-Badea/CLI-Task-Tracker.git

chmod +x task_tracker.py

sudo ln -s "$(pwd)/task_tracker.py" /usr/local/bin/task-cli
```

# Information

Each task has the following structure:
```json
{
  "id": 1,
  "description": "Buy groceries",
  "status": "todo",
  "createdAt": "2026-04-17T20:00:00",
  "updatedAt": "2026-04-17T20:00:00"
}
```

Tasks are stored in ~/.task-cli/
