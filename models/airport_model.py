class AirportRegistry:
    def __init__(self):
        # Dictionary menyimpan detail bandara
        self.airports = {}

    def is_valid_code(self, code):
        return isinstance(code, str) and len(code) == 3 and code.isalpha()

    def add_airport(self, code, name, city):
        code = code.upper().strip()
        if not self.is_valid_code(code):
            return False, "Kode bandara harus 3 huruf alfabet (contoh: CGK)."
        if code in self.airports:
            return False, f"Kode bandara {code} sudah terdaftar."

        self.airports[code] = {
            "code": code,
            "name": name.strip(),
            "city": city.strip()
        }
        return True, f"Bandara {code} berhasil ditambahkan."

    def update_airport(self, code, new_name, new_city):
        code = code.upper().strip()
        if code not in self.airports:
            return False, f"Bandara {code} tidak ditemukan."
        self.airports[code]["name"] = new_name.strip()
        self.airports[code]["city"] = new_city.strip()
        return True, f"Data bandara {code} berhasil diperbarui."

    def search_airport(self, code):
        return self.airports.get(code.upper().strip())

    def get_all_airports(self):
        # Mengembalikan dalam bentuk Array List
        return list(self.airports.values())