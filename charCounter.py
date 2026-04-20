import os

def hitung_karakter_ascii(target_path):
    total_karakter = 0
    files_to_process = []

    if os.path.isfile(target_path):
        files_to_process.append(target_path)
        print(f"Mode: Scan File Tunggal")
    elif os.path.isdir(target_path):
        print(f"Mode: Scan Seluruh Folder")
        for root, dirs, files in os.walk(target_path):
            for file_name in files:
                files_to_process.append(os.path.join(root, file_name))
    else:
        print(f"Path tidak valid: {target_path}")
        return

    print(f"Target: {target_path}\n" + "-"*40)

    for file_path in files_to_process:
        jumlah_per_file = 0
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                konten = f.read()
                for char in konten:
                    if ord(char) < 128 and char not in ['\n', '\r']:
                        jumlah_per_file += 1
            
            print(f"{os.path.basename(file_path)}: {jumlah_per_file} karakter")
            total_karakter += jumlah_per_file
            
        except Exception as e:
            print(f"Gagal membaca {os.path.basename(file_path)}: {e}")

    print("-" * 40)
    print(f"TOTAL KARAKTER ASCII: {total_karakter}")
path_pilihan = r"C:\yourfiles"

hitung_karakter_ascii(path_pilihan)