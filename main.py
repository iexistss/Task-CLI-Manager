import argparse
import json
tasks_path = '/Users/iexists/task tracker cli/tasks.json'

with open(tasks_path,"r") as f:
    tasks = json.load(f)
print(tasks)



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
    args = parser.parse_args()
    args.func(args)

def update_task(args):
   index = None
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
    index = None
    for task in tasks:
     if task["id"] == args.id:
      index = tasks.index(task)
      break
     else:
       print(f"Task with id {args.id} not found")
    


    new_task = {
        "id": max(task["id"] for task in tasks) + 1 if tasks else 1,
        "description": args.description,
        "status": "to-do",
        "createdat": "",
        "updatedat": ""
    }
    tasks.append(new_task)
    with open(tasks_path, 'w') as f:
        json.dump(tasks, f, indent=4)
    print(f"Task added: {new_task}")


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

    

