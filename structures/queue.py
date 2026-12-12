def create_queue():
    # Membuat struktur data Queue (FIFO) kosong berbasis dictionary pointer.
    return {"front": None, "rear": None}


def is_queue_empty(queue):
    return queue["front"] is None


def enqueue(queue, item):
    # Menambahkan elemen ke bagian belakang (rear) antrean.
    new_node = {"data": item, "next": None}
    if is_queue_empty(queue):
        queue["front"] = new_node
        queue["rear"] = new_node
    else:
        queue["rear"]["next"] = new_node
        queue["rear"] = new_node


def dequeue(queue):
    #Mengambil dan menghapus elemen dari bagian depan (front) antrean.
    if is_queue_empty(queue):
        return None
    removed_data = queue["front"]["data"]
    queue["front"] = queue["front"]["next"]
    if queue["front"] is None:
        queue["rear"] = None
    return removed_data