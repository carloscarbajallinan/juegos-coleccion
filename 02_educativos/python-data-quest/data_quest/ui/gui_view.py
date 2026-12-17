import sys
import tkinter as tk
import customtkinter as ctk
from data_quest.engine.models import PlayerProfile, Challenge, World, ValidationResult
from data_quest.engine.code_validator import CodeValidator
from data_quest.engine.state_manager import StateManager
from data_quest.worlds.registry import WorldRegistry

class DataQuestGUI(ctk.CTk):
    """Ventana interactiva de Python Data Quest con CustomTkinter."""

    def __init__(self):
        super().__init__()

        self.title("Python Data Quest: The MCDN Chronicles")
        self.geometry("1200x780")
        self.minsize(1000, 680)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.profile = StateManager.load_profile()
        self.current_world = WorldRegistry.get_world(1)
        self.current_challenge = self.current_world.challenges[0] if self.current_world else None

        self._build_layout()
        self._load_challenge(self.current_challenge)

    def _build_layout(self):
        # Grid principal: 2 columnas (Sidebar izq, Contenido der)
        self.grid_columnconfigure(0, weight=0, minsize=280)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ----------------- SIDEBAR -----------------
        self.sidebar = ctk.CTkFrame(self, width=280, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew", padx=0, pady=0)
        self.sidebar.grid_rowconfigure(5, weight=1)

        # Título del juego
        self.logo_label = ctk.CTkLabel(
            self.sidebar, text="PYTHON DATA QUEST",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 5))

        self.sub_logo = ctk.CTkLabel(
            self.sidebar, text="MCDN • Universidad de Lima",
            font=ctk.CTkFont(size=12, slant="italic"), text_color="#7FA8D9"
        )
        self.sub_logo.grid(row=1, column=0, padx=20, pady=(0, 15))

        # Tarjeta de Perfil
        self.profile_card = ctk.CTkFrame(self.sidebar, corner_radius=10, fg_color="#1E222D")
        self.profile_card.grid(row=2, column=0, padx=15, pady=5, sticky="ew")

        self.player_label = ctk.CTkLabel(
            self.profile_card, text=f"👤 {self.profile.name} (Nivel {self.profile.level})",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        self.player_label.pack(padx=10, pady=(10, 2))

        xp_target = self.profile.level * 250
        xp_ratio = min(1.0, self.profile.xp / xp_target) if xp_target > 0 else 1.0
        self.xp_bar = ctk.CTkProgressBar(self.profile_card, width=200)
        self.xp_bar.set(xp_ratio)
        self.xp_bar.pack(padx=10, pady=5)

        self.xp_text = ctk.CTkLabel(
            self.profile_card, text=f"XP: {self.profile.xp} / {xp_target}",
            font=ctk.CTkFont(size=11), text_color="#9AA0A6"
        )
        self.xp_text.pack(padx=10, pady=(0, 10))

        # Selector de Mundo
        self.world_select_label = ctk.CTkLabel(
            self.sidebar, text="SECTORES ACTIVOS:",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        self.world_select_label.grid(row=3, column=0, padx=20, pady=(15, 5), sticky="w")

        world_options = [
            f"Mundo {w.number}: {w.title}" + ("" if w.number in self.profile.unlocked_worlds else " 🔒")
            for w in WorldRegistry.get_all_worlds()
        ]
        self.world_dropdown = ctk.CTkOptionMenu(
            self.sidebar, values=world_options,
            command=self._on_world_selected
        )
        self.world_dropdown.grid(row=4, column=0, padx=15, pady=5, sticky="ew")

        # Lista deslizable de desafíos del mundo
        self.challenges_scroll = ctk.CTkScrollableFrame(self.sidebar, label_text="Desafíos del Sector")
        self.challenges_scroll.grid(row=5, column=0, padx=15, pady=10, sticky="nsew")
        self._populate_challenge_list()

        # ----------------- CONTENIDO PRINCIPAL -----------------
        self.main_content = ctk.CTkFrame(self, corner_radius=0, fg_color="#14171F")
        self.main_content.grid(row=0, column=1, sticky="nsew", padx=0, pady=0)
        self.main_content.grid_columnconfigure(0, weight=1)
        self.main_content.grid_rowconfigure(2, weight=1)

        # Encabezado del Reto
        self.header_frame = ctk.CTkFrame(self.main_content, fg_color="#1E222D", corner_radius=8)
        self.header_frame.grid(row=0, column=0, sticky="ew", padx=15, pady=(15, 10))

        self.challenge_title = ctk.CTkLabel(
            self.header_frame, text="", font=ctk.CTkFont(size=18, weight="bold"),
            text_color="#58A6FF"
        )
        self.challenge_title.pack(anchor="w", padx=15, pady=(10, 2))

        self.challenge_obj = ctk.CTkLabel(
            self.header_frame, text="", font=ctk.CTkFont(size=13),
            wraplength=850, justify="left", text_color="#E6EDF3"
        )
        self.challenge_obj.pack(anchor="w", padx=15, pady=(0, 10))

        # Pestañas de Contexto Pedagógico (Analogía, Trampa, Pistas)
        self.tabview = ctk.CTkTabview(self.main_content, height=130)
        self.tabview.grid(row=1, column=0, sticky="ew", padx=15, pady=(0, 10))

        self.tab_analogy = self.tabview.add("🏢 Analogía de Negocio")
        self.tab_gotcha = self.tabview.add("⚠️ La Trampa Común")
        self.tab_hints = self.tabview.add("💡 Pistas")

        self.analogy_label = ctk.CTkLabel(self.tab_analogy, text="", wraplength=820, justify="left")
        self.analogy_label.pack(anchor="w", padx=10, pady=5)

        self.gotcha_label = ctk.CTkLabel(self.tab_gotcha, text="", wraplength=820, justify="left", text_color="#FF7B72")
        self.gotcha_label.pack(anchor="w", padx=10, pady=5)

        self.hints_label = ctk.CTkLabel(self.tab_hints, text="", wraplength=820, justify="left", text_color="#7EE787")
        self.hints_label.pack(anchor="w", padx=10, pady=5)

        # Área de Código y Consola (Split Horizontal)
        self.code_panel = ctk.CTkFrame(self.main_content, fg_color="transparent")
        self.code_panel.grid(row=2, column=0, sticky="nsew", padx=15, pady=0)
        self.code_panel.grid_columnconfigure(0, weight=6)
        self.code_panel.grid_columnconfigure(1, weight=4)
        self.code_panel.grid_rowconfigure(1, weight=1)

        # Editor de Código (Izquierda)
        self.editor_header = ctk.CTkLabel(
            self.code_panel, text="💻 TERMINAL DE CÓDIGO PYTHON",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        self.editor_header.grid(row=0, column=0, sticky="w", pady=(0, 5))

        self.code_editor = ctk.CTkTextbox(
            self.code_panel, font=ctk.CTkFont(family="Consolas", size=13),
            wrap="none", corner_radius=6, fg_color="#0D1117"
        )
        self.code_editor.grid(row=1, column=0, sticky="nsew", padx=(0, 5))

        # Consola de Resultados / Batalla (Derecha)
        self.console_header = ctk.CTkLabel(
            self.code_panel, text="🛡️ RESULTADOS & FEEDBACK ANALÍTICO",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        self.console_header.grid(row=0, column=1, sticky="w", pady=(0, 5))

        self.console_output = ctk.CTkTextbox(
            self.code_panel, font=ctk.CTkFont(family="Consolas", size=12),
            wrap="word", corner_radius=6, fg_color="#0D1117"
        )
        self.console_output.grid(row=1, column=1, sticky="nsew", padx=(5, 0))

        # Barra de Acciones Inferior
        self.action_bar = ctk.CTkFrame(self.main_content, fg_color="transparent")
        self.action_bar.grid(row=3, column=0, sticky="ew", padx=15, pady=15)

        self.reset_btn = ctk.CTkButton(
            self.action_bar, text="Restaurar Plantilla",
            fg_color="#30363D", hover_color="#484F58", width=140,
            command=self._reset_code
        )
        self.reset_btn.pack(side="left")

        self.run_btn = ctk.CTkButton(
            self.action_bar, text="⚡ EJECUTAR CÓDIGO & VALIDAR",
            font=ctk.CTkFont(size=13, weight="bold"),
            fg_color="#238636", hover_color="#2EA043", width=220, height=36,
            command=self._run_code
        )
        self.run_btn.pack(side="right")

    def _populate_challenge_list(self):
        for widget in self.challenges_scroll.winfo_children():
            widget.destroy()

        if not self.current_world:
            return

        for ch in self.current_world.challenges:
            completed = self.profile.is_challenge_completed(ch.challenge_id)
            status_symbol = "✔" if completed else "⚪"
            color = "#238636" if completed else "#30363D"

            btn_text = f"{status_symbol} {ch.title.split(':')[0]}"
            if ch.is_boss:
                btn_text = f"🔥 {btn_text}"

            btn = ctk.CTkButton(
                self.challenges_scroll, text=btn_text,
                fg_color=color, anchor="w",
                command=lambda c=ch: self._load_challenge(c)
            )
            btn.pack(fill="x", pady=4)

    def _on_world_selected(self, choice: str):
        w_num = int(choice.split()[1].replace(":", ""))
        if w_num not in self.profile.unlocked_worlds:
            self._log_console("⚠️ Este sector está bloqueado. Supera al Boss del sector previo para abrirlo.\n", "#FF7B72")
            return
        self.current_world = WorldRegistry.get_world(w_num)
        self._populate_challenge_list()
        if self.current_world.challenges:
            self._load_challenge(self.current_world.challenges[0])

    def _load_challenge(self, challenge: Challenge):
        if not challenge:
            return
        self.current_challenge = challenge
        self.challenge_title.configure(text=f"{challenge.title} (+{challenge.xp_reward} XP)")
        self.challenge_obj.configure(text=f"Objetivo: {challenge.objective}")

        self.analogy_label.configure(text=challenge.business_analogy)
        self.gotcha_label.configure(text=challenge.gotcha_alert)

        hints_str = "\n".join([f"• {h}" for h in challenge.hints])
        self.hints_label.configure(text=hints_str)

        self.code_editor.delete("1.0", tk.END)
        self.code_editor.insert("1.0", challenge.starter_code)

        self.console_output.delete("1.0", tk.END)
        self._log_console(f"Módulo '{challenge.challenge_id}' listo. Escribe tu solución y presiona 'EJECUTAR CÓDIGO'.\n")

    def _reset_code(self):
        if self.current_challenge:
            self.code_editor.delete("1.0", tk.END)
            self.code_editor.insert("1.0", self.current_challenge.starter_code)
            self._log_console("Código plantilla restablecido.\n")

    def _run_code(self):
        if not self.current_challenge:
            return

        user_code = self.code_editor.get("1.0", tk.END)
        self.console_output.delete("1.0", tk.END)
        self._log_console("⚡ Evaluando solución en sandbox seguro...\n")

        result: ValidationResult = CodeValidator.evaluate(self.current_challenge, user_code)

        if result.stdout_output:
            self._log_console(f"--- Salida del Script ---\n{result.stdout_output}\n")

        if result.success:
            self._log_console(f"\n{result.feedback}\n", "#7EE787")
            if not self.profile.is_challenge_completed(self.current_challenge.challenge_id):
                self.profile.mark_challenge_completed(self.current_challenge.challenge_id)
                leveled = self.profile.add_xp(result.xp_earned)
                self._log_console(f"⭐ ¡+{result.xp_earned} XP Acreditados!\n", "#D29922")
                if leveled:
                    self._log_console(f"🎉 ¡SUBISTE DE NIVEL! Ahora eres Nivel {self.profile.level}.\n", "#A371F7")

                if self.current_challenge.is_boss:
                    next_w = self.current_world.number + 1
                    if next_w not in self.profile.unlocked_worlds:
                        self.profile.unlocked_worlds.append(next_w)
                        self._log_console(f"🔓 ¡MUNDO {next_w} DESBLOQUEADO!\n", "#58A6FF")

                StateManager.save_profile(self.profile)
                self._update_hud()
                self._populate_challenge_list()
        else:
            self._log_console(f"\n{result.feedback}\n", "#FF7B72")
            if result.gotcha_triggered:
                self._log_console(f"⚠️ Gotcha Detectado: {result.gotcha_triggered}\n", "#D29922")

    def _update_hud(self):
        self.player_label.configure(text=f"👤 {self.profile.name} (Nivel {self.profile.level})")
        xp_target = self.profile.level * 250
        ratio = min(1.0, self.profile.xp / xp_target) if xp_target > 0 else 1.0
        self.xp_bar.set(ratio)
        self.xp_text.configure(text=f"XP: {self.profile.xp} / {xp_target}")

    def _log_console(self, text: str, color: str = None):
        self.console_output.insert(tk.END, text)
        self.console_output.see(tk.END)

def main():
    app = DataQuestGUI()
    app.mainloop()

if __name__ == "__main__":
    main()
