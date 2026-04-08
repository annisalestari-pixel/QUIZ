# Static Uneven Load Distribution Simulation
# semua task dibagi di awal sebelum proses berjalan

import time

total_task = 11
total_processor = 3

print("=== Static Uneven Load Distribution ===")
print("Jumlah Task :", total_task)
print("Jumlah Processor :", total_processor)
print()

# menghitung pembagian task dasar
basic_task = total_task // total_processor
sisa_task = total_task % total_processor

print("Perhitungan pembagian:")
print("Task per processor (dasar) =", basic_task)
print("Sisa task =", sisa_task)
print()

# menentukan distribusi task ke setiap processor
distribution = []

for i in range(total_processor):
    if i < sisa_task:
        distribution.append(basic_task + 1)
    else:
        distribution.append(basic_task)

print("Distribusi task ke setiap processor:", distribution)
print("Distribusi ini sudah ditentukan di awal (static).")
print()

# simulasi eksekusi task
task_id = 1

print("=== Proses Eksekusi Task ===")
print()

for p in range(total_processor):

    print("Processor", p+1, "mulai menjalankan task")

    for j in range(distribution[p]):
        print("Processor", p+1, "sedang mengerjakan Task", task_id)
        time.sleep(0.3)
        task_id += 1

    print("Processor", p+1, "telah menyelesaikan semua tasknya")
    print()

print("Semua processor telah menyelesaikan tugasnya.")
print("Ideal distribution tercapai karena semua task telah dibagi dan dijalankan.")