import tkinter as tk
import requests
import json

def summarize():
    t = text.get("1.0", tk.END)
    data = {
        "model":"llama3.2",
        "prompt":f"summarize:\n\n{t}",
        "stream": False
    }
    r = requests.post("http://localhost:11434/api/generate",json=data)
    result = json.loads(r.text)['response']
    output.delete("1.0", tk.END)
    output.insert(tk.END,result)
    
root = tk.Tk()
root.title("Text Summarizer")

text  =tk.Text(root,height=5);text.pack()
tk.Button(root,text="Summarize",command=summarize).pack()
output=tk.Text(root,height=5);output.pack()
root.mainloop()