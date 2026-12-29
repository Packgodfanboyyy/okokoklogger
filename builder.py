import os
import sys
import subprocess
import tkinter as tk
from tkinter import messagebox

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "bot_core.py")
OUT_SCRIPT = os.path.join(HERE, "_bot_final.py")
APP_NAME = "DiscordLoggerBot"


def build_exe():
    token = token_box.get("1.0", "end").strip()
    channel = channel_entry.get().strip()
    if not token or not channel:
        messagebox.showerror("Missing", "Token and channel ID both required.")
        return
    if not channel.isdigit():
        messagebox.showerror("Bad channel ID", "Channel ID must be a number.")
        return
    if not os.path.isfile(TEMPLATE):
        messagebox.showerror("Missing", "bot_core.py not found next to builder.")
        return

    with open(TEMPLATE, "r", encoding="utf-8") as f:
        tmpl = f.read()

    safe_token = token.replace("\\", "\\\\").replace('"', '\\"')
    final = tmpl.replace("__TOKEN__", safe_token).replace(
        "__CHANNEL_ID__", channel
    )

    with open(OUT_SCRIPT, "w", encoding="utf-8") as f:
        f.write(final)

    status.set("Building EXE...")
    root.update_idletasks()

    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--onefile", "--windowed", "--noconsole",
        "--name", APP_NAME,
        "--distpath", os.path.join(HERE, "dist"),
        "--workpath", os.path.join(HERE, "build"),
        "--specpath", HERE,
        OUT_SCRIPT,
    ]

    try:
        subprocess.run(cmd, check=True, cwd=HERE)
    except subprocess.CalledProcessError as e:
        status.set("Build failed.")
        messagebox.showerror("Build failed", str(e))
        return

    exe_path = os.path.join(HERE, "dist", f"{APP_NAME}.exe")
    status.set(f"Done -> {exe_path}")
    messagebox.showinfo("Shipped", f"EXE ready:\n{exe_path}")


def install_deps():
    status.set("Installing dependencies...")
    root.update_idletasks()
    try:
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "--upgrade",
             "pyinstaller", "discord.py-self", "pynput", "watchdog"],
            check=True,
        )
        status.set("Dependencies OK.")
    except subprocess.CalledProcessError as e:
        status.set("Install failed.")
        messagebox.showerror("pip failed", str(e))


root = tk.Tk()
root.title("Rick's LoggerBot Builder")
root.geometry("580x420")
root.configure(bg="#111")

tk.Label(
    root, text="Discord token (user token)",
    bg="#111", fg="#eee", font=("Consolas", 10)
).pack(pady=(12, 4))

token_box = tk.Text(
    root, height=4, width=64, bg="#1c1c1c", fg="#9f9",
    insertbackground="#9f9", font=("Consolas", 10), relief="flat"
)
token_box.pack(padx=12, pady=6)

tk.Label(
    root, text="Log channel ID (right-click channel -> Copy ID)",
    bg="#111", fg="#eee", font=("Consolas", 10)
).pack(pady=(10, 4))

channel_entry = tk.Entry(
    root, width=30, bg="#1c1c1c", fg="#9f9",
    insertbackground="#9f9", font=("Consolas", 11), relief="flat"
)
channel_entry.pack(pady=4)

status = tk.StringVar(value="Idle.")
tk.Label(
    root, textvariable=status, bg="#111", fg="#9cf",
    font=("Consolas", 9), anchor="w"
).pack(fill="x", padx=12, pady=(8, 8))

btn_frame = tk.Frame(root, bg="#111")
btn_frame.pack(pady=4)

tk.Button(
    btn_frame, text="Install deps", command=install_deps,
    bg="#333", fg="#fff", width=14, relief="flat"
).pack(side="left", padx=6)

tk.Button(
    btn_frame, text="Generate EXE", command=build_exe,
    bg="#0a7", fg="#fff", width=16, relief="flat",
    font=("Consolas", 10, "bold")
).pack(side="left", padx=6)

root.mainloop()
