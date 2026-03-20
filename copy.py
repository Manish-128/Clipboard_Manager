import tkinter as tk
from evdev import InputDevice, ecodes, categorize
import threading
import pyperclip
import time
from queue import Queue

q = Queue()
root = tk.Tk()
root.title("Clipboard Manager")
root.geometry("400x500")
root.maxsize(400, 500)
root.withdraw()

def on_focus_out(event):
    if event.widget == root:
        root.withdraw()

root.bind("<FocusOut>", on_focus_out)

def hide_window():
    root.withdraw()

root.protocol("WM_DELETE_WINDOW", hide_window)


canvas = tk.Canvas(root, bg="#f0f0f0")
scrollbar = tk.Scrollbar(root, orient="vertical", command=canvas.yview)
container_frame = tk.Frame(canvas, bg="#f0f0f0")

container_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=container_frame, anchor="nw", width=380)
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

def insert_item_to_container(container_frame, copied_item):
    card = tk.Frame(container_frame, height=50, bd=1, relief="groove", bg="white")
    card.pack_propagate(False) 
    card.pack(fill="x", pady=2, padx=5)

    lbl = tk.Label(card, text=copied_item, bg="white", anchor="nw", justify="left", font=("Arial", 10))
    lbl.pack(side="left", fill="both", expand=True, padx=10)    

    lbl.bind("<Button-1>", lambda e, txt=copied_item: pyperclip.copy(txt))


def input_listener():
    device = InputDevice("/dev/input/event3")
    pressed_keys = set()
    
    for event in device.read_loop():
        if event.type == ecodes.EV_KEY:
            key_event = categorize(event)
            key = key_event.keycode
            state = key_event.keystate

            if state == 1: 
                pressed_keys.add(key)
            elif state == 0: 
                pressed_keys.discard(key)

            ctrl_held = "KEY_LEFTCTRL" in pressed_keys or "KEY_RIGHTCTRL" in pressed_keys
            alt_held = "KEY_LEFTALT" in pressed_keys or "KEY_RIGHTALT" in pressed_keys
            
            if (ctrl_held and state == 1) and (alt_held and state == 1):
                if key in ["KEY_1","KEY_2","KEY_3","KEY_4","KEY_5","KEY_6","KEY_7","KEY_8","KEY_9",]:
                    index = ["KEY_1","KEY_2","KEY_3","KEY_4","KEY_5","KEY_6","KEY_7","KEY_8","KEY_9",].index(key)
                    copy_item = q.get_item_at(index)
                    pyperclip.copy(copy_item)
                elif key == "KEY_F":
                    for widget in container_frame.winfo_children():
                        widget.destroy()
                    index = 0
                    for item_text in q.farr[::-1] if q.arr else []:
                        item_height = min(max(len(item_text) / 5, 50), 100)

                        card = tk.Frame(container_frame, height=item_height, bd=1, relief="groove", bg="white")
                        card.pack_propagate(False) 
                        card.pack(fill="x", pady=2, padx=5)
                        
                        # FIX 2: Added anchor="nw" and justify="left" here
                        lbl = tk.Label(card, text=item_text, bg="white", anchor="nw", justify="left", font=("Arial", 10))
                        lbl.pack(side="left", fill="both", expand=True, padx=10)
                        
                        og_text = q.arr[::-1][index]
                        lbl.bind("<Button-1>", lambda e, txt=og_text: pyperclip.copy(txt))
                        index += 1
                    root.after(0, root.deiconify)
                    root.after(0, root.attributes, "-topmost", True)
                    root.after(0, root.focus_force)
            
            elif ctrl_held and state == 1:
                if key == "KEY_C":
                    time.sleep(0.1)
                    copied_item = pyperclip.paste()
                    
                    first_char_found = False
                    formatted_copied_item = ""
                    for chars in copied_item:
                        if chars == "\n":
                            first_char_found = False
                            formatted_copied_item += chars
                            continue
                        if chars != " ":
                            first_char_found = True
                        if first_char_found:
                            formatted_copied_item += chars
                        else:
                            continue
                        
                    q.enqueue(copied_item, formatted_copied_item)
                    item_height = min(max(len(formatted_copied_item) / 5, 50), 100)
                    card = tk.Frame(container_frame, height=item_height, bd=1, relief="groove", bg="white")
                    card.pack_propagate(False) 
                    card.pack(fill="x", pady=2, padx=5)
                    
                    lbl = tk.Label(card, text=formatted_copied_item, bg="white", anchor="nw", justify="left", font=("Arial", 10))
                    lbl.pack(side="left", fill="both", expand=True, padx=10)

                    lbl.bind("<Button-1>", lambda e, txt=copied_item: pyperclip.copy(txt))
                elif key == "KEY_V":
                    q.get_last()
                

listener_thread = threading.Thread(target=input_listener, daemon=True)
listener_thread.start()

root.mainloop()


