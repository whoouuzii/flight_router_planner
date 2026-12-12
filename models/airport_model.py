def create_airport_registry():
    """Membuat penyimpanan data bandara berbasis Dictionary (Hash Map)."""
    return {}


def validate_iata_code(code):
    """Validasi kode IATA: harus 3 huruf alfabet."""
    cleaned = code.strip().upper()
    if len(cleaned) != 3 or not cleaned.isalpha():
        return False, "Kode bandara harus terdiri dari 3 huruf alfabet (contoh: CGK)."
    return True, cleaned


def add_airport(registry, code, name, city):
    """Menambahkan bandara baru ke dalam dictionary."""
    valid, result = validate_iata_code(code)
    if not valid:
        return False, result

    code = result
    if code in registry:
        return False, f"Kode bandara '{code}' sudah terdaftar."

    registry[code] = {
        "code": code,
        "name": name.strip(),
        "city": city.strip(),
    }
    return True, f"Bandara {code} ({name.strip()}) berhasil ditambahkan."


def update_airport(registry, code, new_name, new_city):
    """Memperbarui nama dan kota bandara yang sudah ada."""
    code = code.strip().upper()
    if code not in registry:
        return False, f"Kode bandara '{code}' tidak ditemukan."

    registry[code]["name"] = new_name.strip()
    registry[code]["city"] = new_city.strip()
    return True, f"Data bandara {code} berhasil diperbarui."


def search_airport(registry, code):
    """Mencari data bandara berdasarkan kode IATA dengan kompleksitas O(1)."""
    return registry.get(code.strip().upper())


def get_all_airports(registry):
    """Mengembalikan seluruh data bandara dalam bentuk Array List."""
    return list(registry.values())