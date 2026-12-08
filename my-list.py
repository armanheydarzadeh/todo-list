class Task:
        def __init__(self , name , discription , priority):
            self.name = name
            self.discription = discription
            self.priority = priority
        
   
        def __str__(self):
            return f"name : {self.name} | discription : {self.discription} | priority : {self.priority}"
        
        
        def to_csv_row(self):
            return [self.name , self.discription , self.priority]
        
        
import csv 
import os



class ToDoList:
    def __init__(self , filename = "tasks.csv"):
        self.tasks = []
        self.filename = filename
        self.load_from_file()
    def add_task(self , name ,  discription="" , priority = "avrage"):
        task = Task(name , discription , priority)
        self.tasks.append(task)
        self.save_to_file()
        print(f"{name} added")
        
        
    def remove_task(self , index):
        if 0 <= index < len(self.tasks):
            removed = self.tasks.pop(index)
            self.save_to_file()
            print(f"{removed.name},deleted")
        else:
            print("undefined")
            
    def show_tasks(self):
        if not self.tasks:
            return 
        
        for i , task in enumerate(self.tasks , 1):
            print(f"{i} . {task}")
    
    
    def save_to_file(self):
        try:
            with open(self.filename , 'w' , newline='' , encoding = 'utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(["priority" , "discription" , "name"])
                for task in self.tasks :
                    writer.writerow(task.to_csv_row())
            print("done!")
        except Exception as e:
            print(f"error : {e}")
            
            
    def load_from_file(self):
        if not os.path.exists(self.filename):
            print(f"{self.filename} not found")
            return 
        
        try:
            with open(self.filename , "r" , encoding = "utf-8") as file :
                reader = csv.reader(file)
                next(reader)
                for row in reader:
                    if len(row) >= 3 :
                        name , discription , priority = row
                        self.tasks.append(Task(name , discription , priority))
            print(f"{self.filename} is uploaded in {len(self.tasks)}")
        except Exception as e :
            print(f" error is : {e}")
            
            
            
def show_menu():
    print("To_Do_List")    
    print("1. add a task")
    print("2. delete a task")
    print("3.show the tasks")
    print("4. save the list")
    print("5. upload from file")
    print("6. exit")
    
def get_priority():
    while True:
        priority = input("priority : ").strip()
        if priority in ["down" , "avrage" , "up"]:
            return priority
    print("wrong!")
    
    
    
def main():
    todo = ToDoList()
    while True :
        show_menu()
        choice = input("what is your choice : ").strip()
        if choice == "1":
            name = input("user name : ").strip()
            if not name :
                print("error")
                continue
            discription = input("discription : ").strip()
            priority = get_priority()
            todo.add_task(name , discription , priority)
        elif choice == "2":
            if not todo.tasks:
                print("empty")
                continue
         
            todo.show_tasks()
            try:
                index = int(input("number of task to delete :")) - 1
                todo.remove_task(index)
            except ValueError :
                print("wrong number")
        elif choice == "3":
            todo.show_tasks()
        elif choice == "4":
            todo.save_to_file()
        elif choice == "5":
            todo.tasks = []
            todo.load_from_file()
        elif choice == "6":
            print("bye")
            break
        else:
            print("wrong number")
            
            
if __name__ == "__main__":
    main()
            
            
        
            
        
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            