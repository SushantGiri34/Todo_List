def to_do():
    print("✅ Welcome to the TODO!")
    print("Choose your option:\n1) Add\n2) Delete\n3) Show\n4) Exit")

    todo = []

    while True:
        user_input = input("\nEnter option (1/2/3/4): ")

        if user_input == '1':
            task = input("Enter the task to add: ")
            todo.append(task)
            print(f"✅ Task added: {task}")

        elif user_input == '2':
            task = input("Enter the task to remove: ")
            if task in todo:
                todo.remove(task)
                print(f"❌ Task removed: {task}")
            else:
                print("⚠️ Task not found in list.")

        elif user_input == '3':
            if todo:
                print("\n📝 Your To-Do List:")
                for i, task in enumerate(todo, 1):
                    print(f"{i}. {task}")
            else:
                print("📭 List is empty!")

        elif user_input == '4':
            print("🙏 Thank you for using the To-Do App!")
            break

        else:
            print("⚠️ Invalid option, try again.")

to_do()
