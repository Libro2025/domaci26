import tkinter as tk
from PIL import ImageTk, Image

root = tk.Tk()
root.geometry("1024x720")
root.title('List of products')

fruit_info = {
    "Apple": "A crisp and juicy fruit, sweet or slightly sour. Rich in fiber and vitamin C.",
    "Banana": "A soft, sweet tropical fruit. A great source of energy and potassium.",
    "Meat": "Fresh meat, rich in protein, iron and vitamin B12. Must be cooked before eating.",
    "Cheese": "A dairy product made from milk. Rich in calcium and protein, from mild to strong in taste."
}

fruit_images = {
    "Apple": "apple.jpg",
    "Banana": "banana.jpg"
}

def show_item_info(event):
    selection = listbox.curselection()
    name = listbox.get(selection)

    items_info.configure(state="normal")

    image = Image.open(fruit_images[name])
    image = image.resize((50, 50))
    photo = ImageTk.PhotoImage(image)

    items_info.delete("1.0", tk.END)
    items_info.insert(tk.END, fruit_info[name])

    image_label.config(image=photo)
    image_label.image = photo

    items_info.configure(state="disabled")


products_list = ["Apple", "Banana", "Meat", "Cheese"]

listbox = tk.Listbox(root, height=30)
listbox.pack(side="left", padx=30)

for item in products_list:
    listbox.insert(tk.END, item)

listbox.bind("<<ListboxSelect>>", show_item_info)

items_info = tk.Text(root, width=50, height="30", font=("Arial", 14), wrap="word")
items_info.pack(side="left")

image_label = tk.Label(root, width=50, height="30", bg="#fff")
image_label.pack(side="left", padx="20")

root.mainloop()