# TASK_4: Basic Keylogger
"""
A simple keylogger that records keystrokes and saves them to a file.
Note: For educational use only. Running keyloggers may violate privacy or local laws.
"""
import tkinter as tk
from datetime import datetime
import os

LOG_FILE = "keylog.txt"

class KeyLoggerDemo(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Keystroke Demo (Consent Required)")
        self.geometry("600x250")
        self.resizable(False, False)

        self.recording = False
        self.log_path = os.path.join(os.getcwd(), LOG_FILE)

        # UI
        self.info_label = tk.Label(self, text=(
            "This is a **consent-based** keystroke demo.\n"
            "Only records while this window is focused and recording is ON.\n"
            "Do NOT use for covert monitoring."
        ), justify="left")
        self.info_label.pack(pady=(12,8), padx=12, anchor="w")

        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=6)

        self.start_btn = tk.Button(btn_frame, text="Start Recording", width=16, command=self.start_recording)
        self.start_btn.grid(row=0, column=0, padx=8)

        self.stop_btn = tk.Button(btn_frame, text="Stop Recording", width=16, command=self.stop_recording, state="disabled")
        self.stop_btn.grid(row=0, column=1, padx=8)

        self.clear_btn = tk.Button(btn_frame, text="Clear Log File", width=16, command=self.clear_log)
        self.clear_btn.grid(row=0, column=2, padx=8)

        self.status_var = tk.StringVar(value="Status: Not recording")
        self.status_label = tk.Label(self, textvariable=self.status_var, fg="red")
        self.status_label.pack(pady=(8,4))

        self.tip_label = tk.Label(self, text=(
            "Tip: Focus this window and press keys. Special keys will be shown in [BRACKETS]."
        ), fg="gray")
        self.tip_label.pack(pady=(4,4))

        self.bind_all("<Key>", self.on_key_event)

        self.path_label = tk.Label(self, text=f"Log file: {self.log_path}", fg="blue")
        self.path_label.pack(side="bottom", pady=8)

    def start_recording(self):
        self.recording = True
        self.status_var.set("Status: Recording (window must remain focused)")
        self.status_label.config(fg="green")
        self.start_btn.config(state="disabled")
        self.stop_btn.config(state="normal")
        with open(self.log_path, "a", encoding="utf-8") as f:
            f.write("\n=== Recording started: {} ===\n".format(datetime.now().isoformat(sep=' ', timespec='seconds')))

    def stop_recording(self):
        if self.recording:
            self.recording = False
            self.status_var.set("Status: Not recording")
            self.status_label.config(fg="red")
            self.start_btn.config(state="normal")
            self.stop_btn.config(state="disabled")
            with open(self.log_path, "a", encoding="utf-8") as f:
                f.write("=== Recording stopped: {} ===\n".format(datetime.now().isoformat(sep=' ', timespec='seconds')))

    def clear_log(self):
        if tk.messagebox.askyesno("Clear log", f"Are you sure you want to clear '{LOG_FILE}'?"):
            open(self.log_path, "w", encoding="utf-8").close()
            tk.messagebox.showinfo("Cleared", f"'{LOG_FILE}' cleared.")

    def on_key_event(self, event):
       
        if not self.recording:
            return

        ts = datetime.now().isoformat(sep=' ', timespec='seconds')
        if event.char and event.char.isprintable():
            key_repr = event.char
        else:
            key_repr = f"[{event.keysym}]"

        log_line = f"{ts}  {key_repr}\n"
        try:
            with open(self.log_path, "a", encoding="utf-8") as f:
                f.write(log_line)
        except Exception as e:
            tk.messagebox.showerror("Write error", f"Failed to write to log file: {e}")

if __name__ == "__main__":
    import tkinter.messagebox
    app = KeyLoggerDemo()
    app.mainloop()