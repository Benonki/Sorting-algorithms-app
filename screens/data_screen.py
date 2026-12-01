import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path

from data_service import generate_data, load_data, TYPES


class DataScreen:
    def __init__(self, root):
        self.root = root
        self.data = []
        root.title('Zaawansowane algorytmy sortowania')
        root.geometry('820x600')
        root.minsize(620, 480)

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

        preview = ttk.LabelFrame(main, text='Podgląd danych', padding=10)
        preview.pack(fill='both', expand=True)
        self.info = ttk.Label(preview, text='Brak danych')
        self.info.pack(anchor='w', pady=(0, 6))
        self.source = ttk.Label(preview, text='', wraplength=560)
        self.source.pack(anchor='w')
        area = ttk.Frame(preview)
        area.pack(fill='both', expand=True)
        self.output = tk.Text(area, wrap='word', font=('Consolas', 11), state='disabled')
        scroll = ttk.Scrollbar(area, command=self.output.yview)
        self.output.configure(yscrollcommand=scroll.set)
        scroll.pack(side='right', fill='y')
        self.output.pack(side='left', fill='both', expand=True)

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

    def show_data(self, source):
        self.source.config(text=source)
        self.output.config(state='normal')
        self.output.delete('1.0', 'end')
        if self.data:
            self.info.config(text=f'Liczba elementów: {len(self.data)} | Min: {min(self.data)} | Max: {max(self.data)}')
            self.output.insert('end', ', '.join(map(str, self.data[:1000])))
            if len(self.data) > 1000:
                self.output.insert('end', '\n\nPokazano pierwsze 1000 elementów. Wszystkie dane są w pamięci.')
        else:
            self.info.config(text='Brak danych')
        self.output.config(state='disabled')

