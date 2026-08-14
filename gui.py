import tkinter as tk
from tkinter import ttk, messagebox
from inventory import (
    add_product, modify_product, remove_product,
    list_products, find_product, calculate_inventory_summary,
    initialize_database
)


class InventoryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Gestion de Inventario")
        self.root.geometry("950x700")
        self.root.resizable(True, True)

        initialize_database()

        self.create_header()
        self.create_form()
        self.create_buttons()
        self.create_table()
        self.create_summary()

        self.refresh_table()

    def create_header(self):
        header = ttk.LabelFrame(self.root, padding=10)
        header.pack(fill="x", padx=10, pady=(10, 5))

        ttk.Label(
            header,
            text="Sistema de Gestion de Inventario",
            font=("Segoe UI", 16, "bold")
        ).pack()

        ttk.Label(
            header,
            text="Proyecto de Nivelacion de Logica de Programacion",
            font=("Segoe UI", 10)
        ).pack()

    def create_form(self):
        form_frame = ttk.LabelFrame(self.root, text="Datos del Producto", padding=10)
        form_frame.pack(fill="x", padx=10, pady=5)

        labels = ["ID:", "Nombre:", "Categoria:", "Cantidad:", "Precio:"]
        self.entries = {}

        for i, label in enumerate(labels):
            ttk.Label(form_frame, text=label).grid(row=i, column=0, sticky="w", pady=3)
            entry = ttk.Entry(form_frame, width=40)
            entry.grid(row=i, column=1, sticky="w", pady=3, padx=(10, 0))
            self.entries[label.replace(":", "").lower()] = entry

        self.entries["id"].config(state="normal")

    def create_buttons(self):
        btn_frame = ttk.Frame(self.root)
        btn_frame.pack(fill="x", padx=10, pady=5)

        ttk.Button(btn_frame, text="Registrar", command=self.register_product).pack(side="left", padx=3)
        ttk.Button(btn_frame, text="Modificar", command=self.update_product).pack(side="left", padx=3)
        ttk.Button(btn_frame, text="Eliminar", command=self.delete_product).pack(side="left", padx=3)
        ttk.Button(btn_frame, text="Limpiar", command=self.clear_form).pack(side="left", padx=3)
        ttk.Button(btn_frame, text="Actualizar", command=self.refresh_table).pack(side="left", padx=3)

    def create_table(self):
        table_frame = ttk.LabelFrame(self.root, text="Productos Registrados", padding=10)
        table_frame.pack(fill="both", expand=True, padx=10, pady=5)

        columns = ("ID", "Nombre", "Categoria", "Cantidad", "Precio", "Estado")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=10)

        for col in columns:
            self.tree.heading(col, text=col)
            if col == "ID":
                self.tree.column(col, width=60, anchor="center")
            elif col == "Cantidad":
                self.tree.column(col, width=80, anchor="center")
            elif col == "Precio":
                self.tree.column(col, width=100, anchor="center")
            elif col == "Estado":
                self.tree.column(col, width=100, anchor="center")
            else:
                self.tree.column(col, width=180)

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.tree.bind("<<TreeviewSelect>>", self.on_select)

    def create_summary(self):
        summary_frame = ttk.LabelFrame(self.root, text="Resumen del Inventario", padding=10)
        summary_frame.pack(fill="x", padx=10, pady=(5, 10))

        self.summary_labels = {}
        items = [
            ("total_productos", "Total Productos: 0"),
            ("total_unidades", "Total Unidades: 0"),
            ("valor_total", "Valor Total: $0.00"),
            ("stock_bajo", "Stock Bajo: 0"),
            ("agotados", "Agotados: 0")
        ]

        for key, text in items:
            label = ttk.Label(summary_frame, text=text, font=("Segoe UI", 10))
            label.pack(side="left", padx=15)
            self.summary_labels[key] = label

    def get_form_data(self):
        return {
            "id": self.entries["id"].get().strip(),
            "nombre": self.entries["nombre"].get().strip(),
            "categoria": self.entries["categoria"].get().strip(),
            "cantidad": self.entries["cantidad"].get().strip(),
            "precio": self.entries["precio"].get().strip()
        }

    def fill_form(self, product):
        self.clear_form()
        self.entries["id"].insert(0, str(product["id"]))
        self.entries["id"].config(state="disabled")
        self.entries["nombre"].insert(0, product["nombre"])
        self.entries["categoria"].insert(0, product["categoria"])
        self.entries["cantidad"].insert(0, str(product["cantidad"]))
        self.entries["precio"].insert(0, str(product["precio"]))

    def clear_form(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)
        self.entries["id"].config(state="normal")
        self.selected_id = None

    def register_product(self):
        data = self.get_form_data()

        if not data["id"] or not data["nombre"] or not data["categoria"] or not data["cantidad"] or not data["precio"]:
            messagebox.showwarning("Advertencia", "Todos los campos son obligatorios.")
            return

        try:
            data["id"] = int(data["id"])
        except ValueError:
            messagebox.showerror("Error", "El ID debe ser un numero entero.")
            return

        success, message = add_product(data)
        if success:
            messagebox.showinfo("Exito", message)
            self.clear_form()
            self.refresh_table()
        else:
            messagebox.showerror("Error", message)

    def update_product(self):
        if not hasattr(self, 'selected_id') or self.selected_id is None:
            messagebox.showwarning("Advertencia", "Seleccione un producto de la tabla para modificar.")
            return

        data = self.get_form_data()
        data["id"] = self.selected_id

        try:
            data["cantidad"] = int(data["cantidad"])
        except ValueError:
            messagebox.showerror("Error", "La cantidad debe ser un numero entero.")
            return

        try:
            data["precio"] = float(data["precio"])
        except ValueError:
            messagebox.showerror("Error", "El precio debe ser un numero valido.")
            return

        success, message = modify_product(data)
        if success:
            messagebox.showinfo("Exito", message)
            self.clear_form()
            self.refresh_table()
        else:
            messagebox.showerror("Error", message)

    def delete_product(self):
        if not hasattr(self, 'selected_id') or self.selected_id is None:
            messagebox.showwarning("Advertencia", "Seleccione un producto de la tabla para eliminar.")
            return

        confirm = messagebox.askyesno(
            "Confirmar Eliminacion",
            f"Esta seguro de eliminar el producto con ID {self.selected_id}?"
        )
        if confirm:
            success, message = remove_product(self.selected_id)
            if success:
                messagebox.showinfo("Exito", message)
                self.clear_form()
                self.refresh_table()
            else:
                messagebox.showerror("Error", message)

    def on_select(self, event):
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            values = item["values"]
            self.selected_id = values[0]
            self.fill_form({
                "id": values[0],
                "nombre": values[1],
                "categoria": values[2],
                "cantidad": values[3],
                "precio": values[4]
            })

    def refresh_table(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        products = list_products()

        for p in products:
            precio_formato = f"${p['precio']:.2f}"
            self.tree.insert("", "end", values=(
                p["id"], p["nombre"], p["categoria"],
                p["cantidad"], precio_formato, p["estado"]
            ))

        self.update_summary(products)

    def update_summary(self, products):
        summary = calculate_inventory_summary(products)
        self.summary_labels["total_productos"].config(
            text=f"Total Productos: {summary['total_productos']}"
        )
        self.summary_labels["total_unidades"].config(
            text=f"Total Unidades: {summary['total_unidades']}"
        )
        self.summary_labels["valor_total"].config(
            text=f"Valor Total: ${summary['valor_total']:.2f}"
        )
        self.summary_labels["stock_bajo"].config(
            text=f"Stock Bajo: {summary['stock_bajo']}"
        )
        self.summary_labels["agotados"].config(
            text=f"Agotados: {summary['agotados']}"
        )


def main():
    root = tk.Tk()
    app = InventoryApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
