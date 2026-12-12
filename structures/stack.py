def create_stack():
    # Membuat Struktur data Stack (LIFO) kosong berbasis dictionary pointer.
    return {"top": None}

def is_stack_empty(stack):
    return stack["top"] is None

def push(stack, item):
    # Menambahkan elemen ke puncak (top tumpukan).
    new_node = {"data": item, "next": stack["top"]}
    stack["top"] = new_node

def pop(stack):
    # Mengambil dan menghapus elemen dari puncak (top) tumpukan.
    if is_stack_empty(stack):
        return None
    removed_data = stack["top"]["data"]
    stack["top"] = stack["top"]["next"]
    return removed_data