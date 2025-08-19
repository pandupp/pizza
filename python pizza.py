import math
import random

def buat_pizza(diameter=20):
    """
    Fungsi untuk "memasak" pizza dalam bentuk ASCII Art.
    """
    radius = diameter // 2
    pizza = []
    
    # Membuat bentuk lingkaran untuk dasar pizza
    for i in range(diameter + 1):
        baris = []
        for j in range(diameter + 1):
            # Menggunakan rumus lingkaran: (x-a)^2 + (y-b)^2 <= r^2
            if math.sqrt((i - radius)**2 + (j - radius)**2) <= radius:
                baris.append(".") # Ini adonan dan kejunya
            else:
                baris.append(" ") # Di luar pizza
        pizza.append(baris)
        
    # Menambahkan pinggiran (crust)
    for i in range(diameter + 1):
        for j in range(diameter + 1):
            jarak = math.sqrt((i - radius)**2 + (j - radius)**2)
            if radius - 2 < jarak <= radius:
                pizza[i][j] = "~" # Simbol untuk pinggiran

    # Menambahkan topping 'o' (peperoni/sosis) secara acak
    jumlah_topping = diameter // 2
    for _ in range(jumlah_topping):
        while True:
            x = random.randint(0, diameter)
            y = random.randint(0, diameter)
            # Pastikan topping ada di dalam pizza, bukan di luar atau di pinggiran
            if pizza[x][y] == ".":
                pizza[x][y] = "o"
                break

    # Mencetak pizza ke terminal
    print("Selamat menikmati Pizza Koding!")
    print("-" * (diameter + 4))
    for baris in pizza:
        print("  " + "".join(baris) + "  ")
    print("-" * (diameter + 4))
    print("Topping: o = Peperoni, . = Keju, ~ = Pinggiran Roti")

# --- Jalankan Resepnya ---
buat_pizza(diameter=24)