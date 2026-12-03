import time
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path

from data_service import generate_data, load_data, TYPES
from sorting_algorithms import ALGORITHMS, is_sorted

PREVIEW_LIMIT = 1000


class DataScreen:
    def __init__(self, root):
        self.root = root
        self.data = []
        self.result = []
        root.title('Zaawansowane algorytmy sortowania')
        root.geometry('1000x760')
        root.minsize(760, 600)

        main = ttk.Frame(root, padding=18)
        main.pack(fill='both', expand=True)
        ttk.Label(main, text='Zaawansowane algorytmy sortowania',
                  font=('Arial', 18, 'bold')).pack(anchor='w', pady=(0, 15))

        generator = ttk.LabelFrame(main, text='Generowanie danych', padding=12)
        generator.pack(fill='x', pady=(0, 10))
        self.count = tk.StringVar(value='1000')
        self.minimum = tk.StringVar(value='0')
        self.maximum = tk.StringVar(value='10000')
        self.kind = tk.StringVar(value=TYPES[0])

        for row, (label, variable) in enumerate((('Liczba elementów:', self.count),
                                                ('Minimalna wartość:', self.minimum),
                                                ('Maksymalna wartość:', self.maximum))):
            ttk.Label(generator, text=label).grid(row=row, column=0, sticky='w', pady=4)
            ttk.Entry(generator, textvariable=variable).grid(row=row, column=1, sticky='ew', padx=10)
        ttk.Label(generator, text='Organizacja danych:').grid(row=3, column=0, sticky='w', pady=4)
        ttk.Combobox(generator, textvariable=self.kind, values=TYPES,
                     state='readonly').grid(row=3, column=1, sticky='ew', padx=10)
        generator.columnconfigure(1, weight=1)
        ttk.Button(generator, text='Generuj dane', command=self.generate).grid(row=4, column=0, columnspan=2, sticky='ew', pady=(10, 0))

        actions = ttk.Frame(main)
        actions.pack(fill='x', pady=(0, 10))
        ttk.Button(actions, text='Wczytaj CSV / TXT', command=self.load).pack(side='left')
        ttk.Button(actions, text='Wyczyść dane', command=self.clear).pack(side='left', padx=8)

        sorting = ttk.LabelFrame(main, text='Sortowanie', padding=12)
        sorting.pack(fill='x', pady=(0, 10))
        names = list(ALGORITHMS)
        self.algorithm = tk.StringVar(value=names[0])
        ttk.Label(sorting, text='Algorytm:').grid(row=0, column=0, sticky='w')
        ttk.Combobox(sorting, textvariable=self.algorithm, values=names,
                     state='readonly').grid(row=0, column=1, sticky='ew', padx=10)
        ttk.Button(sorting, text='Sortuj', command=self.sort).grid(row=0, column=2, sticky='e')
        sorting.columnconfigure(1, weight=1)

        panes = ttk.Frame(main)
        panes.pack(fill='both', expand=True)
        panes.columnconfigure(0, weight=1, uniform='pane')
        panes.columnconfigure(1, weight=1, uniform='pane')
        panes.rowconfigure(0, weight=1)

        preview = ttk.LabelFrame(panes, text='Podgląd danych', padding=10)
        preview.grid(row=0, column=0, sticky='nsew', padx=(0, 5))
        self.info = ttk.Label(preview, text='Brak danych')
        self.info.pack(anchor='w', pady=(0, 6))
        self.source = ttk.Label(preview, text='', wraplength=420)
        self.source.pack(anchor='w')
        self.output = self.create_text_area(preview)

        result = ttk.LabelFrame(panes, text='Wynik sortowania', padding=10)
        result.grid(row=0, column=1, sticky='nsew', padx=(5, 0))
        self.result_info = ttk.Label(result, text='Brak wyniku')
        self.result_info.pack(anchor='w', pady=(0, 6))
        self.result_status = ttk.Label(result, text='', wraplength=420)
        self.result_status.pack(anchor='w')
        self.result_output = self.create_text_area(result)

    def create_text_area(self, parent):
        area = ttk.Frame(parent)
        area.pack(fill='both', expand=True)
        text = tk.Text(area, wrap='word', font=('Consolas', 11), state='disabled')
        scroll = ttk.Scrollbar(area, command=text.yview)
        text.configure(yscrollcommand=scroll.set)
        scroll.pack(side='right', fill='y')
        text.pack(side='left', fill='both', expand=True)
        return text

    def generate(self):
        try:
            data = generate_data(int(self.count.get()), int(self.minimum.get()),
                                 int(self.maximum.get()), self.kind.get())
        except ValueError as error:
            messagebox.showerror('Błąd', str(error))
            return
        self.data = data
        self.show_data('Generator: ' + self.kind.get())

    def load(self):
        path = filedialog.askopenfilename(filetypes=[('Dane CSV / TXT', '*.csv *.txt'), ('Wszystkie pliki', '*.*')])
        if not path:
            return
        try:
            data = load_data(path)
        except (OSError, ValueError) as error:
            messagebox.showerror('Błąd wczytywania', str(error))
            return
        self.data = data
        self.show_data('Plik: ' + Path(path).name)

    def clear(self):
        self.data = []
        self.show_data('')

    def sort(self):
        if not self.data:
            messagebox.showwarning('Brak danych', 'Najpierw wygeneruj lub wczytaj dane.')
            return
        name = self.algorithm.get()
        self.root.config(cursor='watch')
        self.root.update_idletasks()
        try:
            start = time.perf_counter()
            self.result = ALGORITHMS[name](self.data)
            elapsed = time.perf_counter() - start
        except (ValueError, MemoryError) as error:
            messagebox.showerror('Błąd sortowania', str(error) or 'Za mało pamięci.')
            return
        finally:
            self.root.config(cursor='')
        self.show_result(name, elapsed)

    def show_data(self, source):
        self.source.config(text=source)
        if self.data:
            self.info.config(text=f'Liczba elementów: {len(self.data)} | Min: {min(self.data)} | Max: {max(self.data)}')
            self.fill_text(self.output, self.data)
        else:
            self.info.config(text='Brak danych')
            self.fill_text(self.output, [])
        self.result = []
        self.show_result('')

    def show_result(self, name, elapsed=None):
        if self.result:
            correct = is_sorted(self.result) and len(self.result) == len(self.data)
            self.result_info.config(text=f'Algorytm: {name} | Czas: {elapsed * 1000:.2f} ms')
            self.result_status.config(
                text=f'Liczba elementów: {len(self.result)} | Poprawnie posortowane: {"TAK" if correct else "NIE"}',
                foreground='green' if correct else 'red')
        else:
            self.result_info.config(text='Brak wyniku')
            self.result_status.config(text='')
        self.fill_text(self.result_output, self.result)

    def fill_text(self, widget, values):
        widget.config(state='normal')
        widget.delete('1.0', 'end')
        if values:
            widget.insert('end', ', '.join(map(str, values[:PREVIEW_LIMIT])))
            if len(values) > PREVIEW_LIMIT:
                widget.insert('end', f'\n\nPokazano pierwsze {PREVIEW_LIMIT} elementów. Wszystkie dane są w pamięci.')
        widget.config(state='disabled')