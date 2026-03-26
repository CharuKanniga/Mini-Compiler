import tkinter as tk
from tkinter import messagebox
import mini_compiler

def compile_code():
    expr = entry.get()
    if expr == "":
        messagebox.showerror("Error", "Please enter an expression")
        return
    
    output_text.delete(1.0, tk.END)
    
    tokens, token_info = mini_compiler.lexical_analyzer(expr)

    output_text.insert(tk.END, "--- LEXICAL ANALYSIS ---\n")
    for token, typ in token_info:
        output_text.insert(tk.END, f"{token} : {typ}\n")

    postfix = mini_compiler.infix_to_postfix(tokens)
    tree = mini_compiler.build_parse_tree(postfix)

    output_text.insert(tk.END, "\nPostfix: " + " ".join(postfix) + "\n")
    output_text.insert(tk.END, "Prefix: " + mini_compiler.prefix(tree) + "\n")
    output_text.insert(tk.END, "Postfix Expression: " + mini_compiler.postfix_expr(tree) + "\n\n")

    tac = mini_compiler.generate_intermediate(postfix)

    output_text.insert(tk.END, "Three Address Code:\n")
    for line in tac:
        output_text.insert(tk.END, line + "\n")

    opt = mini_compiler.optimize_code(tac)

    output_text.insert(tk.END, "\nOptimized Code:\n")
    for line in opt:
        output_text.insert(tk.END, line + "\n")


# GUI Window
window = tk.Tk()
window.title("Mini Compiler")
window.geometry("650x500")

label = tk.Label(window, text="Enter Expression:", font=("Arial", 14))
label.pack()

entry = tk.Entry(window, width=40, font=("Arial", 14))
entry.pack()

compile_button = tk.Button(window, text="Compile", command=compile_code, font=("Arial", 12))
compile_button.pack()

output_text = tk.Text(window, height=20, width=75)
output_text.pack()

window.mainloop()