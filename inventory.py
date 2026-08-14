from database import (
    create_table, insert_product, get_all_products,
    get_product_by_id, update_product, delete_product, product_exists
)


def determine_status(cantidad):
    if cantidad == 0:
        return "Agotado"
    elif cantidad <= 5:
        return "Stock bajo"
    else:
        return "Disponible"


def validate_product(product, is_update=False):
    errors = []

    if not is_update:
        id_str = str(product.get("id", "")).strip()
        if not id_str:
            errors.append("El ID es obligatorio.")
        elif not id_str.isdigit():
            errors.append("El ID debe ser un numero entero.")
        elif int(id_str) <= 0:
            errors.append("El ID debe ser un numero positivo.")
        else:
            product["id"] = int(id_str)

    nombre = product.get("nombre", "").strip()
    if not nombre:
        errors.append("El nombre es obligatorio.")

    categoria = product.get("categoria", "").strip()
    if not categoria:
        errors.append("La categoria es obligatoria.")

    cantidad = product.get("cantidad", "")
    cantidad_str = str(cantidad).strip()
    if not cantidad_str:
        errors.append("La cantidad es obligatoria.")
    elif not cantidad_str.isdigit() or int(cantidad_str) < 0:
        errors.append("La cantidad debe ser un numero entero no negativo.")
    else:
        product["cantidad"] = int(cantidad_str)

    precio = product.get("precio", "")
    precio_str = str(precio).strip()
    if not precio_str:
        errors.append("El precio es obligatorio.")
    else:
        try:
            precio_val = float(precio_str)
            if precio_val < 0:
                errors.append("El precio debe ser un numero no negativo.")
            else:
                product["precio"] = round(precio_val, 2)
        except ValueError:
            errors.append("El precio debe ser un numero valido.")

    return errors


def add_product(product):
    id_val = product["id"]
    if product_exists(id_val):
        return False, "Ya existe un producto con ese ID."

    errors = validate_product(product)
    if errors:
        return False, "\n".join(errors)

    product["estado"] = determine_status(product["cantidad"])
    insert_product(product)
    return True, "Producto registrado exitosamente."


def modify_product(product):
    existing = get_product_by_id(product["id"])
    if not existing:
        return False, "No se encontro un producto con ese ID."

    errors = validate_product(product, is_update=True)
    if errors:
        return False, "\n".join(errors)

    product["estado"] = determine_status(product["cantidad"])
    update_product(product)
    return True, "Producto modificado exitosamente."


def remove_product(product_id):
    existing = get_product_by_id(product_id)
    if not existing:
        return False, "No se encontro un producto con ese ID."

    delete_product(product_id)
    return True, "Producto eliminado exitosamente."


def list_products():
    products = get_all_products()
    for p in products:
        p["estado"] = determine_status(p["cantidad"])
    return products


def find_product(product_id):
    product = get_product_by_id(product_id)
    if product:
        product["estado"] = determine_status(product["cantidad"])
    return product


def calculate_inventory_summary(products):
    total_productos = len(products)
    total_unidades = sum(p["cantidad"] for p in products)
    valor_total = sum(p["cantidad"] * p["precio"] for p in products)
    stock_bajo = sum(1 for p in products if p["cantidad"] > 0 and p["cantidad"] <= 5)
    agotados = sum(1 for p in products if p["cantidad"] == 0)

    return {
        "total_productos": total_productos,
        "total_unidades": total_unidades,
        "valor_total": round(valor_total, 2),
        "stock_bajo": stock_bajo,
        "agotados": agotados
    }


def initialize_database():
    create_table()
