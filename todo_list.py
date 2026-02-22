tugas = []
def menu():
    print('''==PROGRAM TO DO LIST===
1. Add Tugas
2. Detail Tugas
3. Tandai Selesai
4. Delete Tugas
5. Cari Tugas Berdasarkan Hari
6. Statistik
7. Keluar''')
def add():
    print('\n=== TAMBAH TUGAS ===')
    nama = input("Masukkan nama tugas: ")
    dosen = input("Masukkan nama dosen: ")
    matkul = input("Masukkan nama matkul: ")
    catatan = input("Masukkan catatan: ")
    hari = input('Masukkan nama hari: ')
    data = {
        'nama': nama,
        'dosen': dosen,
        'matkul': matkul,
        'catatan': catatan,
        'status': 'belum selesai',
        'hari': hari
    }
    tugas.append(data)
    print('📢 Tugas sudah ditambahkan\n')
def detail():
    print('=== DETAIL TUGAS ===')
    if len(tugas) > 0:
        for i, duty in enumerate(tugas, start=1):
            print(f'{i}. {duty['nama']}|{duty['dosen']}|{duty['matkul']}')
            print(f'''  catatan\t:{duty['catatan']}
  status\t:{duty['status']}\n''')
    else:
        print('✖️  Tidak ada tugas\n')
        
def tandai():
    detail()
    print('=== TANDAI TUGAS ===')
    if len(tugas) > 0:
        nomor = int(input('Masukkan nomor yang ingin kamu tandai selesai: '))
        tugas[nomor-1]['status']= 'selesai'
        print('☑️ Tugas berhasil ditandai selesai\n')
        detail()
    else:
        print('✖️  Tidak ada Tugas')
def hapus():
    detail()
    if len(tugas) > 0:
        hapus = int(input('Masukkan nomor yang ingin kamu hapus: '))
        if tugas[hapus-1]['status'] == 'belum selesai':
            y = input('yakin mau menghapus tugas? y/n : ').lower()
            if y == 'y':
                tugas.pop(hapus-1)
                print('🗑️  Tugas berhasil dihapus')
                detail()
            else:
                print('❌  Tugas batal dihapus')
        else:
            tugas.pop(hapus-1)
            print('🗑️  Tugas berhasil dihapus\n')
            detail()
def carihari():
    if len(tugas) > 0:
        day = input("Masukkan nama hari: ").lower()

        for t in tugas:
            if day == t["hari"]:
                print(f"📅 {day.upper()} | {t['matkul']} - {t['dosen']}")
                print(f"   Tugas : {t['nama']}")
                print()
    else:
        print("❎ Tidak ada tugas\n")
def lihat_statistik():
    print('📊 STATISTIK TUGAS')
    print('-'*30)
    total = len(tugas)
    selesai = 0

    for s in tugas:
        if s['status'] == 'selesai':
            selesai += 1

    belum = total - selesai
    if len(tugas) > 0:
        persen = (selesai/total)*100
    else:
        persen = 0
    
    panjang_progress = 10
    progress_selesai = int((persen/100)*panjang_progress)
    progress_belum = panjang_progress - progress_selesai
    progress = "🟩"*progress_selesai + '-'*progress_belum

    print(f'Total tugas\t: {total}')
    print(f'Total selesai\t: {selesai}')
    print(f'Total belum\t: {belum}')
    print(f'Persentase\t: {float(persen)}%')
    print(f'Progress\t:{progress}{persen}%')

    # status produktif
    if persen == 100:
        print(f'Status\t\t: Sangat Produktif')
    elif persen >= 70:
        print(f'Status\t\t: Produktif')
    elif persen >= 40:
        print(f'Status\t\t: Cukup Produktif')
    elif persen >= 20:
        print(f'Status\t\t: Tidak Produktif')
    else:
        print(f'Status\t\t: Sangat Tidak Produktif')
    print('-'*30)
    
while True:
    menu()
    pilih = input("masukkan pilihan: ")
    if pilih == '1':
        add()
    elif pilih == '2':
        detail()
    elif pilih == '3':
        tandai()
    elif pilih == '4':
        hapus()
    elif pilih == '5':
        carihari()
    elif pilih == '6':
        lihat_statistik()
    elif pilih == '7':
        print('program selesai')
        break
    else:
        print('masukkan input yang sesuai😊')

        
