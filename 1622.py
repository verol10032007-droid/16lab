from tkinter import *

def count_calories():
    product = product_entry.get().lower()
    weight = weight_entry.get()
    
    products = { "яблоко": 52, "банан": 89,"хлеб": 265,"сыр": 402,"курица": 165,"греча": 130, "молоко": 60,"яйцо": 155}
    
    if product in products:
        cal = products[product] * int(weight) / 100
        result_label.config(text=f"{product}: {cal:.0f} калорий")
    else:
        result_label.config(text="Такой продукт не найден!")
    
    product_entry.delete(0, END)
    weight_entry.delete(0, END)

root = Tk()
root.title("Калькулятор калорий")
root.geometry("350x300")
root.config(bg="#f0f0f0")

Label(root, text=" Калькулятор калорий", font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=15)

Label(root, text="Продукт:", font=("Arial", 12), bg="#f0f0f0").pack()
product_entry = Entry(root, font=("Arial", 12))
product_entry.pack(pady=5)

Label(root, text="Вес (граммы):", font=("Arial", 12), bg="#f0f0f0").pack()
weight_entry = Entry(root, font=("Arial", 12))
weight_entry.pack(pady=5)

Button(root, text="Посчитать", command=count_calories, font=("Arial", 10, "bold"), bg="green", fg="white").pack(pady=15)

result_label = Label(root, text="", font=("Arial", 12), bg="#f0f0f0", fg="blue")
result_label.pack(pady=10)

Label(root, text="Доступные продукты:\nяблоко, банан, хлеб, сыр,\nкурица, рис, молоко, яйцо", font=("Arial", 9), bg="#f0f0f0", fg="gray").pack(pady=10)

root.mainloop()
