import os
from colorama import Fore, Style, init

init(autoreset=True)

tasks = []
filename = "manager.txt"

def add_task():
    task = input("Введите задачу, которую хотите добавить: ")
    tasks.append({"text": task, "done": False})
    print(Fore.GREEN + "Задача добавлена! ")
    save_tasks()

def show_task():
    if not has_tasks():
        return
    print("Список задач: ")
    for i, task in enumerate(tasks, start=1):
        if task["done"]:
            print(Fore.GREEN + f"{i}. [✓] {task['text']}")
        else:
            print(f"{i}. [ ] {task['text']}")

def delete_task():
    if not has_tasks():
        return
    try:
        show_task()
        deltask = int(input("Введите номер задачи, который хотите удалить: "))
        if 1 <= deltask <= len(tasks):
            deleted = tasks.pop(deltask - 1)
            print(Fore.GREEN + f"Удалена задача: {deleted['text']}.")
            save_tasks()
        else:
            print(Fore.YELLOW + "Такой задачи нет в списке!")
    except ValueError:
        print(Fore.RED + "Вы ввели не цифру! Выход из программы.")
        exit() 

def mark_completed():
    if not has_tasks():
        return
    show_task()
    try:
        update = int(input("Введите номер задачи, у которой хотите изменить статус: "))
        if 1 <= update <= len(tasks):
            mark = tasks[update - 1]
            mark["done"] = not mark["done"]
            if mark["done"]:
                completed = 'выполненная'
            else:
                completed = 'невыполненная'
            print(Fore.GREEN + f"Задача {mark['text']}, отмечена как {completed}.")
            save_tasks()
        else:
            print(Fore.YELLOW + "Такой задачи нет в списке!")
    except ValueError:
        print(Fore.RED + "Вы ввели не цифру! Выход из программы.")
        exit()

def find_task():
    if not has_tasks():
        return 
    answer = input("Введите название задачи, которую хотите найти: ")
    found = []
    for task in tasks:
        if answer.lower() in task['text'].lower():
            found.append(task)
    if not found:
        print(Fore.RED + "Задача с таким названием не найдена!")
    elif len(found) == 1:
        print(Fore.GREEN + f"Найдена 1 задача с подходящим названием:")
        if found[0]['done']:
            print(Fore.GREEN + f"1. [✓] {found[0]['text']}")
        else:
            print(f"1. [ ] {found[0]['text']}")
    else:
        print(Fore.GREEN + f"Найдены {len(found)} задачи с подходящим названием:")
        for i, found_task in enumerate(found, start=1):
            if found_task['done']:
                print(Fore.GREEN + f"{i}. [✓] {found_task['text']}")
            else:
                print(f"{i}. [ ] {found_task['text']}")

def has_tasks():
    if not tasks:
        print(Fore.YELLOW + "Вы не ввели еще ни одну задачу!")
        return False
    return True

def clearmng():
    if not has_tasks():
        return
    answer = input("Вы уверены, что хотите очистить менеджер задач? (Введите: да/д, если уверены): ")
    if answer.lower() in ("да", "д"):
        tasks.clear()
        if len(tasks) == 0:
            print(Fore.GREEN + "Менеджер задач был очищен.")
            save_tasks()
        else:
            print(Fore.RED + "Произошла ошибка, повторите попытку")
    else:
        print(Fore.YELLOW + "Очистка менеджера задач была отменена.")

def sortmng():
    if not has_tasks():
        return
    submitted = []
    notdone = []
    for task in tasks:
        if task['done']:
            submitted.append(task)
        else:
            notdone.append(task)
    if submitted:
        print("Выполненные задачи:")
        for i, task in enumerate(submitted, start=1):
            print(Fore.GREEN + f"{i}. [✓] {task['text']}")    
    if notdone:
        print("Невыполненные задачи:")
        for i, task in enumerate(notdone, start=1):
            print(f"{i}. [ ] {task['text']}")
        

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def show_menu():
    print(
"""
╔════════════════════════════════════╗
║          МЕНЕДЖЕР ЗАДАЧ            ║
╠════════════════════════════════════╣
║ 1. Добавить задачу                 ║
║ 2. Показать задачи                 ║
║ 3. Удалить задачу                  ║
║ 4. Изменить статус задачи          ║
║ 5. Найти задачу по названию        ║
║ 6. Очистка менеджера               ║
║ 7. Отсортировать задачи            ║
║ 8. Выход                           ║
╚════════════════════════════════════╝
""", end='')
    
def pause():
    input("\nНажмите Enter, чтобы продолжить...")
        
def startmng(answer):
    clear_screen()
    show_menu()
    print("")

    while answer != 8:
        if answer == 1:
            add_task()
        elif answer == 2:
            show_task()
        elif answer == 3:
            delete_task()
        elif answer == 4:
            mark_completed()
        elif answer == 5:
            find_task()
        elif answer == 6:
            clearmng()
        elif answer == 7:
            sortmng()
        else:
            print(Fore.YELLOW + "Вы ввели не правильный ввод!")
        
        pause()
        answer = nextStep()
    
    print(Style.BRIGHT + Fore.RED + "Выход из менеджера задач.")

def nextStep():
    try:
        clear_screen()
        show_menu()
        answer = int(input("Введите что хотите сделать: "))
        print("")
        return answer
    except ValueError:
            print(Fore.RED + "Вы ввели не цифру! Выход из программы.")
            exit()

def load_tasks():
    try:
        with open(filename, "r") as myfile:
            for line in myfile:
                task_info = line.split('|')
                status = task_info[0]
                text = task_info[1].strip()
                tasks.append({
                    "text": text, 
                    "done": status == "1"
                    })
    except FileNotFoundError:
        pass

def save_tasks():
    with open(filename, "w") as myfile:
         for task in tasks:
                myfile.write(f"{int(task['done'])}|{task['text']}\n")

try: 
    load_tasks()
    clear_screen()
    show_menu()
    answer = int(input("Введите что хотите сделать: "))
except ValueError:
    print(Fore.RED + "Вы ввели не цифру! Выход из программы.")
    exit()
if answer == 8:
    print("")
    print(Style.BRIGHT + Fore.RED + "Выход из менеджера задач.")
else:
    startmng(answer)