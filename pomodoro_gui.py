#!/usr/bin/env python3
"""Tkinter-based Pomodoro timer GUI."""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox


class PomodoroApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Pomodoro Timer")
        self.root.resizable(False, False)

        self.focus_var = tk.StringVar(value="25")
        self.break_var = tk.StringVar(value="5")
        self.cycles_var = tk.StringVar(value="4")

        self.status_var = tk.StringVar(value="Ready")
        self.time_var = tk.StringVar(value="25:00")

        self.running = False
        self.current_cycle = 0
        self.total_cycles = 0
        self.focus_seconds = 0
        self.break_seconds = 0
        self.remaining_seconds = 0
        self.in_focus_session = True
        self.timer_job: str | None = None

        self._build_ui()

    def _build_ui(self) -> None:
        frame = tk.Frame(self.root, padx=16, pady=16)
        frame.grid(row=0, column=0)

        tk.Label(frame, text="Focus (minutes):").grid(row=0, column=0, sticky="w")
        tk.Entry(frame, textvariable=self.focus_var, width=8).grid(row=0, column=1, padx=(8, 0))

        tk.Label(frame, text="Break (minutes):").grid(row=1, column=0, sticky="w", pady=(8, 0))
        tk.Entry(frame, textvariable=self.break_var, width=8).grid(row=1, column=1, padx=(8, 0), pady=(8, 0))

        tk.Label(frame, text="Cycles:").grid(row=2, column=0, sticky="w", pady=(8, 0))
        tk.Entry(frame, textvariable=self.cycles_var, width=8).grid(row=2, column=1, padx=(8, 0), pady=(8, 0))

        tk.Label(frame, textvariable=self.status_var, font=("Arial", 11)).grid(
            row=3, column=0, columnspan=2, pady=(14, 4)
        )
        tk.Label(frame, textvariable=self.time_var, font=("Courier New", 24, "bold")).grid(
            row=4, column=0, columnspan=2, pady=(0, 12)
        )

        button_row = tk.Frame(frame)
        button_row.grid(row=5, column=0, columnspan=2)

        self.start_button = tk.Button(button_row, text="Start", width=10, command=self.start)
        self.start_button.grid(row=0, column=0, padx=4)

        self.pause_button = tk.Button(button_row, text="Pause", width=10, command=self.pause, state="disabled")
        self.pause_button.grid(row=0, column=1, padx=4)

        self.reset_button = tk.Button(button_row, text="Reset", width=10, command=self.reset)
        self.reset_button.grid(row=0, column=2, padx=4)

    def _parse_positive_int(self, value: str, label: str) -> int:
        try:
            parsed = int(value)
        except ValueError as exc:
            raise ValueError(f"{label} must be an integer.") from exc
        if parsed <= 0:
            raise ValueError(f"{label} must be greater than 0.")
        return parsed

    def _format_seconds(self, seconds: int) -> str:
        mins, secs = divmod(max(0, seconds), 60)
        return f"{mins:02d}:{secs:02d}"

    def _beep(self) -> None:
        self.root.bell()

    def _schedule_tick(self) -> None:
        self.timer_job = self.root.after(1000, self._tick)

    def _cancel_tick(self) -> None:
        if self.timer_job is not None:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None

    def start(self) -> None:
        if self.running:
            return

        if self.remaining_seconds == 0 and self.current_cycle == 0:
            try:
                focus_minutes = self._parse_positive_int(self.focus_var.get(), "Focus")
                break_minutes = self._parse_positive_int(self.break_var.get(), "Break")
                self.total_cycles = self._parse_positive_int(self.cycles_var.get(), "Cycles")
            except ValueError as err:
                messagebox.showerror("Invalid input", str(err))
                return

            self.focus_seconds = focus_minutes * 60
            self.break_seconds = break_minutes * 60
            self.current_cycle = 1
            self.in_focus_session = True
            self.remaining_seconds = self.focus_seconds
            self.time_var.set(self._format_seconds(self.remaining_seconds))

        self.running = True
        self.start_button.config(state="disabled")
        self.pause_button.config(state="normal")
        phase = "Focus" if self.in_focus_session else "Break"
        self.status_var.set(f"Cycle {self.current_cycle}/{self.total_cycles} - {phase}")
        self._schedule_tick()

    def pause(self) -> None:
        if not self.running:
            return
        self.running = False
        self._cancel_tick()
        self.start_button.config(state="normal")
        self.pause_button.config(state="disabled")
        self.status_var.set("Paused")

    def reset(self) -> None:
        self.running = False
        self._cancel_tick()
        self.current_cycle = 0
        self.total_cycles = 0
        self.focus_seconds = 0
        self.break_seconds = 0
        self.remaining_seconds = 0
        self.in_focus_session = True
        self.time_var.set("25:00")
        self.status_var.set("Ready")
        self.start_button.config(state="normal")
        self.pause_button.config(state="disabled")

    def _tick(self) -> None:
        if not self.running:
            return

        self.remaining_seconds -= 1
        self.time_var.set(self._format_seconds(self.remaining_seconds))

        if self.remaining_seconds > 0:
            self._schedule_tick()
            return

        self._beep()

        if self.in_focus_session:
            if self.current_cycle >= self.total_cycles:
                self.running = False
                self.start_button.config(state="disabled")
                self.pause_button.config(state="disabled")
                self.status_var.set("Completed! Great work 🎉")
                messagebox.showinfo("Pomodoro", "All pomodoro cycles completed!")
                return

            self.in_focus_session = False
            self.remaining_seconds = self.break_seconds
            self.status_var.set(f"Cycle {self.current_cycle}/{self.total_cycles} - Break")
            self.time_var.set(self._format_seconds(self.remaining_seconds))
            self._schedule_tick()
            return

        self.current_cycle += 1
        self.in_focus_session = True
        self.remaining_seconds = self.focus_seconds
        self.status_var.set(f"Cycle {self.current_cycle}/{self.total_cycles} - Focus")
        self.time_var.set(self._format_seconds(self.remaining_seconds))
        self._schedule_tick()


def main() -> None:
    root = tk.Tk()
    PomodoroApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
