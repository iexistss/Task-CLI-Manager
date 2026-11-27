import argparse
import json
tasks_path = '/Users/iexists/task tracker cli/tasks.json'

with open(tasks_path,"r") as f:
    tasks = json.load(f)


def main():
    parser = argparse.ArgumentParser(prog="task-cli")   
    sub = parser.add_subparsers(dest="command", required=True)
    p_add = sub.add_parser("add", help="Add a task")
    p_add.add_argument("description")
    p_add.set_defaults(func=add_task)
    p_sub = sub.add_parser("delete", help="Delete a task")
    p_sub.add_argument("id", type=int)
    p_sub.set_defaults(func=delete_task)
    p_update = sub.add_parser("update", help="Update a task")
    p_update.add_argument("id", type=int)
    p_update.add_argument("description")
    p_update.set_defaults(func=update_task)
    p_markdone = sub.add_parser("markdone", help="Mark a task as done")
    p_markdone.add_argument("id", type=int)
    p_markdone.set_defaults(func=mark_done)
    p_markinprogress = sub.add_parser("markinprogress", help="Mark a task as in progress")
    p_markinprogress.add_argument("id", type=int)
    p_markinprogress.set_defaults(func=mark_in_progress)
    p_list= sub.add_parser("list", help="List all tasks")
    p_list.add_argument("choice", choices=["todo", "done", "in-progress"], nargs='?', default=None , help="Filter tasks by status")
    p_list.set_defaults(func=all)
    args = parser.parse_args()
    args.func(args)

#LIST ALL TASKS
def all(args):
 if args.choice == None:
  print(tasks)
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

def mark_done(args):
   tasks_path = '/Users/iexists/task tracker cli/tasks.json'
   for task in tasks:
    if task["id"] == args.id:
     task["status"] = "done"
     with open(tasks_path, 'w') as f:
      json.dump(tasks, f, indent=4)
     print(f"Task with id {args.id} has been updated to 'done' ")
     return
   print(f"Task with id {args.id} not found")

def mark_in_progress(args):
   tasks_path = '/Users/iexists/task tracker cli/tasks.json'
   for task in tasks:
    if task["id"] == args.id:
     task["status"] = "in-progress"
     with open(tasks_path, 'w') as f:
      json.dump(tasks, f, indent=4)
     print(f"Task with id {args.id} has been updated to 'in-progress' ")
     return
   print(f"Task with id {args.id} not found")

def update_task(args):
   tasks_path = '/Users/iexists/task tracker cli/tasks.json'
   for task in tasks:
    if task["id"] == args.id:
     task["description"] = args.description
     with open(tasks_path, 'w') as f:
      json.dump(tasks, f, indent=4)
     print(f"Task with id {args.id} has been updated")
     return
   print(f"Task with id {args.id} not found")

def add_task(args):
 with open(tasks_path,"r") as f:
    tasks = json.load(f)
    new_task = {
        "id": max(task["id"] for task in tasks) + 1 if tasks else 1,
        "description": args.description,
        "status": "todo",
        "createdat": "",
        "updatedat": ""
    }
    tasks.append(new_task)
    with open(tasks_path, 'w') as f:
        json.dump(tasks, f, indent=4)
    print(f"Task added successfully (ID:{new_task['id']})")


def delete_task(args):
   tasks_path = '/Users/iexists/task tracker cli/tasks.json'
   index = None
   for task in tasks:
        if task["id"] == args.id:
           index = tasks.index(task)
           break
   else:
        print(f"Task with id {args.id} not found")
   del tasks[index]
   with open(tasks_path, 'w') as f:
     json.dump(tasks, f, indent=4)
   print(f"Task number {args.id} has been deleted")

    

