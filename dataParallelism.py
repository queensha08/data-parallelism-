from multiprocessing import Pool
import os
import time

# Fungsi utama (SAMA untuk semua data → ini data parallelism)
def process_data_170(x):
    print(f"[Process {os.getpid()}] Memproses data: {x}")
    
    time.sleep(1)  # simulasi proses berat

    # logika kompleks
    if x % 2 == 0:
        result = x * 2
        status = "Genap → dikali 2"
    else:
        result = x ** 2
        status = "Ganjil → dipangkatkan"

    return (x, result, status)


if __name__ == "__main__":
    data_input = list(range(1, 11))

    print("=== DATA PARALLELISM PROCESSING ===\n")

    start_time = time.time()

    # Pool multiprocessing
    with Pool(processes=4) as pool:
        results = pool.map(process_data_170, data_input)

    end_time = time.time()

    print("\n=== HASIL AKHIR ===")
    for data, hasil, status in results:
        print(f"Data {data} → {hasil} ({status})")

    print(f"\nWaktu eksekusi: {end_time - start_time:.2f} detik")