om tkinter import *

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
root.config(bg="