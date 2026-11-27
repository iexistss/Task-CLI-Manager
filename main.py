
import argparse
import json
import datetime

# File where all the tasks are stored
tasks_path = '/Users/iexists/task tracker cli/tasks.json'

# Load the tasks from the JSON file
with open(tasks_path,"r") as f:
    tasks = json.load(f)


def main():
    # Set up the main parser and the different commands
    parser = argparse.ArgumentParser(prog="task-cli")
    sub = parser.add_subparsers(dest="command", required=True)

    # Add command - takes in a task description
    p_add = sub.add_parser("add", help="Add a task")
    p_add.add_argument("description")
    p_add.set_defaults(func=add_task)

    # Delete command - takes in the ID of the task
    p_sub = sub.add_parser("delete", help="Delete a task")
    p_sub.add_argument("id", type=int)
    p_sub.set_defaults(func=delete_task)

    # Update command - takes in the task ID and the new description
    p_update = sub.add_parser("update", help="Update a task")
    p_update.add_argument("id", type=int)
    p_update.add_argument("description")
    p_update.set_defaults(func=update_task)

    # Mark a task as done using its ID
    p_markdone = sub.add_parser("markdone", help="Mark a task as done")
    p_markdone.add_argument("id", type=int)
    p_markdone.set_defaults(func=mark_done)

    # Mark a task as in progress
    p_markinprogress = sub.add_parser("markinprogress", help="Mark a task as in progress")
    p_markinprogress.add_argument("id", type=int)
    p_markinprogress.set_defaults(func=mark_in_progress)

    # List tasks, with the option to filter them by status
    p_list= sub.add_parser("list", help="List all tasks")
    p_list.add_argument("choice", choices=["todo", "done", "in-progress"], nargs='?', default=None, help="Filter tasks by status")
    p_list.set_defaults(func=all)

    # Get the arguments entered by the user and run the right function
    args = parser.parse_args()
    args.func(args)


# LIST ALL TASKS
def all(args):
 # If no filter is given, print all the tasks
 if args.choice == None:
  print(tasks)

 # Otherwise, only print tasks matching the selected status
 elif args.choice == "todo":
  for task in tasks:
    if task["status"] == "todo":
     print(task)

 elif args.choice == "done":
  for task in tasks:
    if task["status"] == "done":
     print(task)

 elif args.choice == "in-progress":
  for task in tasks:
    if task["status"] == "in-progress":
     print(task)
 return


# MARK A TASK AS DONE
def mark_done(args):
   tasks_path = '/Users/iexists/task tracker cli/tasks.json'

   # Find the task using the ID provided
   for task in tasks:
    if task["id"] == args.id:
     # Change its status and save the changes
     task["status"] = "done"
     with open(tasks_path, 'w') as f:
      json.dump(tasks, f, indent=4)
     task["updatedat"] = datetime.datetime.now()

     print(f"Task with id {args.id} has been updated to 'done' ")
     return

   # If the ID doesn't match any task
   print(f"Task with id {args.id} not found")


# MARK A TASK AS IN PROGRESS
def mark_in_progress(args):
   tasks_path = '/Users/iexists/task tracker cli/tasks.json'

   for task in tasks:
    if task["id"] == args.id:

     # Update the status and save the file
     task["status"] = "in-progress"
     with open(tasks_path, 'w') as f:
      json.dump(tasks, f, indent=4)
      task["updatedat"] = datetime.datetime.now()

     print(f"Task with id {args.id} has been updated to 'in-progress' ")
     return

   print(f"Task with id {args.id} not found")


# UPDATE A TASK
def update_task(args):
   tasks_path = '/Users/iexists/task tracker cli/tasks.json'

   # Look for the task that needs to be updated
   for task in tasks:
    if task["id"] == args.id:

     # Replace the old description with the new one
     task["description"] = args.description
     with open(tasks_path, 'w') as f:
      json.dump(tasks, f, indent=4)
     task["updatedat"] = datetime.datetime.now()
     print(f"Task with id {args.id} has been updated")
     return

   print(f"Task with id {args.id} not found")


# ADD A NEW TASK
def add_task(args):
 with open(tasks_path,"r") as f:
    tasks = json.load(f)

    # Create a new task with the next available ID
    new_task = {
        "id": max(task["id"] for task in tasks) + 1 if tasks else 1,
        "description": args.description,
        "status": "todo",
        "createdat": datetime.datetime.now(),
        "updatedat": datetime.datetime.now()
    }

    # Add it to the list and save everything back to the file
    tasks.append(new_task)
    with open(tasks_path, 'w') as f:
        json.dump(tasks, f, indent=4)

    print(f"Task added successfully (ID:{new_task['id']})")


# DELETE A TASK
def delete_task(args):
   tasks_path = '/Users/iexists/task tracker cli/tasks.json'
   index = None

   # Find the position of the task we want to delete
   for task in tasks:
        if task["id"] == args.id:
           index = tasks.index(task)
        break

   # If the task isn't found, print a message
   else:
        print(f"Task with id {args.id} not found")

   # Remove the task and save the updated list
   del tasks[index]
   with open(tasks_path, 'w') as f:
     json.dump(tasks, f, indent=4)

   print(f"Task number {args.id} has been deleted")
