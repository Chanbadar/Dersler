import numpy as np
import matplotlib.pyplot as plt

def read_tsp(file_path):
    """TSPLIB formatındaki dosyaları okur."""
    coords = []
    with open(file_path, 'r') as f:
        node_coord_start = False
        for line in f:
            if "NODE_COORD_SECTION" in line:
                node_coord_start = True
                continue
            if "EOF" in line or line.strip() == "":
                break
            if node_coord_start:
                parts = line.strip().split()
                # Bazı dosyalarda satır başı boşluk olabilir, o yüzden filtreliyoruz
                parts = [p for p in parts if p]
                if len(parts) >= 3:
                    coords.append([float(parts[1]), float(parts[2])])
    return np.array(coords)

def calculate_dist(path, coords):
    """Verilen bir rotanın toplam mesafesini hesaplar."""
    distance = 0
    for i in range(len(path)):
        p1 = coords[path[i]]
        p2 = coords[path[(i + 1) % len(path)]]
        distance += np.linalg.norm(p1 - p2)
    return distance

def plot_convergence(history_dict, title):
    """Yakınsama grafiğini çizer."""
    plt.figure(figsize=(10, 6))
    for name, hist in history_dict.items():
        plt.plot(hist, label=f"Veri Seti: {name}")
    plt.title(f"{title} Performans Analizi")
    plt.xlabel("İterasyon / Jenerasyon")
    plt.ylabel("En İyi Mesafe (Fitness)")
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.show()
