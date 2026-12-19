import customtkinter as ctk

from gui.themes import AppTheme


class StatusBar(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, height=42, corner_radius=0, fg_color=AppTheme.SURFACE)
        self.grid_propagate(False)
        self.grid_columnconfigure(1, weight=1)
        self.module_label = ctk.CTkLabel(self, text="HOME", text_color=AppTheme.MUTED, font=(AppTheme.FONT, 11, "bold"))
        self.module_label.grid(row=0, column=0, padx=24, sticky="w")
        self.status_label = ctk.CTkLabel(self, text="● Ready to play", text_color=AppTheme.ACCENT, font=AppTheme.SMALL_FONT)
        self.status_label.grid(row=0, column=1)
        self.version_label = ctk.CTkLabel(self, text="PUZZLE STUDIO  /  1.0", text_color=AppTheme.SUBTLE, font=(AppTheme.FONT, 10, "bold"))
        self.version_label.grid(row=0, column=2, padx=24, sticky="e")

    def update_module(self, module_name):
        self.module_label.configure(text=module_name.upper().replace("_", " "))

    def update_status(self, status):
        self.status_label.configure(text=f"● {status}")
