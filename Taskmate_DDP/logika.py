from datetime import datetime
from typing import Dict, List, Optional


# =====================================================================
# FITUR 1: Task Management (Model Data & Validasi)
# =====================================================================
class Task:
    """Merepresentasikan satu objek tugas beserta atribut status dan prioritas."""

    STATUS_VALID = ("Belum Dikerjakan", "Sedang Dikerjakan", "Selesai")
    PRIORITAS_VALID = ("Rendah", "Sedang", "Tinggi")

    def __init__(
        self,
        task_id: int,
        judul: str,
        deadline: str,  # Format: YYYY-MM-DD
        progress: str = "Belum Dikerjakan",
        prioritas: str = "Sedang",
    ) -> None:
        # Menyimpan identitas unik tugas
        self.task_id = task_id
        # Menyimpan judul/nama tugas
        self.judul = judul
        # Menyimpan tanggal tenggat (deadline)
        self.deadline = deadline
        # Fitur 3 - Task Progress: status pengerjaan tugas
        self.progress = progress
        # Fitur 4 - Priority Task: tingkat prioritas tugas
        self.prioritas = prioritas

    def __str__(self) -> str:
        return (
            f"[{self.task_id}] {self.judul} | Deadline: {self.deadline} | "
            f"Progress: {self.progress} | Prioritas: {self.prioritas}"
        )


def validasi_input(
    judul: str,
    deadline: str,
    progress: str = "Belum Dikerjakan",
    prioritas: str = "Sedang",
) -> None:
    """Memvalidasi input tugas sebelum disimpan atau diubah; raise ValueError jika tidak valid."""
    # Memastikan judul tidak kosong
    if not judul or not judul.strip():
        raise ValueError("Judul tugas tidak boleh kosong.")

    # Memastikan format tanggal deadline sesuai YYYY-MM-DD
    try:
        datetime.strptime(deadline, "%Y-%m-%d")
    except ValueError as exc:
        raise ValueError("Format deadline harus YYYY-MM-DD (contoh: 2026-12-25).") from exc

    # Memastikan status progress berada pada daftar yang diizinkan
    if progress not in Task.STATUS_VALID:
        raise ValueError(f"Progress harus salah satu dari: {', '.join(Task.STATUS_VALID)}")

    # Memastikan prioritas berada pada daftar yang diizinkan
    if prioritas not in Task.PRIORITAS_VALID:
        raise ValueError(f"Prioritas harus salah satu dari: {', '.join(Task.PRIORITAS_VALID)}")


# =====================================================================
# FITUR 1 (Lanjutan): Operasi CRUD Tugas
# =====================================================================
def tambah_tugas(
    daftar_tugas: List[Task],
    judul: str,
    deadline: str,
    progress: str = "Belum Dikerjakan",
    prioritas: str = "Sedang",
) -> Task:
    """Menambahkan tugas baru ke dalam daftar setelah melalui validasi_input()."""
    # Validasi seluruh input terlebih dahulu
    validasi_input(judul, deadline, progress, prioritas)

    # Menghasilkan ID baru (inkremental dari ID terbesar yang ada)
    next_id = max((t.task_id for t in daftar_tugas), default=0) + 1

    # Membuat objek Task baru dan memasukkannya ke list
    tugas_baru = Task(
        task_id=next_id,
        judul=judul.strip(),
        deadline=deadline,
        progress=progress,
        prioritas=prioritas,
    )
    daftar_tugas.append(tugas_baru)
    return tugas_baru


def edit_tugas(
    daftar_tugas: List[Task],
    task_id: int,
    judul: Optional[str] = None,
    deadline: Optional[str] = None,
    progress: Optional[str] = None,
    prioritas: Optional[str] = None,
) -> bool:
    """Mengubah data tugas berdasarkan task_id; mengembalikan True jika berhasil."""
    for tugas in daftar_tugas:
        if tugas.task_id == task_id:
            # Menggunakan nilai lama jika parameter tidak diisi (None)
            judul_baru = judul.strip() if judul is not None else tugas.judul
            deadline_baru = deadline if deadline is not None else tugas.deadline
            progress_baru = progress if progress is not None else tugas.progress
            prioritas_baru = prioritas if prioritas is not None else tugas.prioritas

            # Validasi perubahan sebelum diterapkan
            validasi_input(judul_baru, deadline_baru, progress_baru, prioritas_baru)

            tugas.judul = judul_baru
            tugas.deadline = deadline_baru
            tugas.progress = progress_baru
            tugas.prioritas = prioritas_baru
            return True
    return False


def hapus_tugas(daftar_tugas: List[Task], task_id: int) -> bool:
    """Menghapus tugas berdasarkan task_id; mengembalikan True jika ditemukan dan terhapus."""
    for i, tugas in enumerate(daftar_tugas):
        if tugas.task_id == task_id:
            daftar_tugas.pop(i)
            return True
    return False


# =====================================================================
# FITUR 2: Deadline Reminder (Filter berdasarkan Tanggal)
# =====================================================================
def filter_deadline(daftar_tugas: List[Task], tanggal_batas: str) -> List[Task]:
    """Menampilkan/mengembalikan tugas yang tenggatnya <= tanggal_batas (YYYY-MM-DD)."""
    # Validasi format tanggal target
    batas_dt = datetime.strptime(tanggal_batas, "%Y-%m-%d").date()

    hasil = [
        t for t in daftar_tugas
        if datetime.strptime(t.deadline, "%Y-%m-%d").date() <= batas_dt
    ]
    # Urutkan dari deadline paling dekat
    hasil.sort(key=lambda t: t.deadline)
    return hasil


# =====================================================================
# FITUR 5: Task Statistics (Ringkasan Jumlah Tugas)
# =====================================================================
def hitung_statistik(daftar_tugas: List[Task]) -> Dict[str, object]:
    """Menghitung ringkasan jumlah tugas berdasarkan total, progress, dan prioritas."""
    statistik_progress = {status: 0 for status in Task.STATUS_VALID}
    statistik_prioritas = {prio: 0 for prio in Task.PRIORITAS_VALID}

    for tugas in daftar_tugas:
        statistik_progress[tugas.progress] = statistik_progress.get(tugas.progress, 0) + 1
        statistik_prioritas[tugas.prioritas] = statistik_prioritas.get(tugas.prioritas, 0) + 1

    return {
        "total": len(daftar_tugas),
        "per_progress": statistik_progress,
        "per_prioritas": statistik_prioritas,
    }


# =====================================================================
# TAMPILAN: Daftar Tugas & Dashboard Ringkasan
# =====================================================================
def tampilkan_daftar_tugas(daftar_tugas: List[Task], judul_bagian: str = "Daftar Tugas") -> None:
    """Mencetak daftar tugas ke terminal."""
    print(f"\n=== {judul_bagian} ===")
    if not daftar_tugas:
        print("Belum ada tugas.")
        return
    for tugas in daftar_tugas:
        print(tugas)


def tampilkan_dashboard(daftar_tugas: List[Task], tanggal_acuan: str = "2026-12-20") -> None:
    """Menampilkan ringkasan statistik, pengingat deadline, dan daftar tugas."""
    stats = hitung_statistik(daftar_tugas)
    mendekati = filter_deadline(daftar_tugas, tanggal_acuan)

    print("\n================ DASHBOARD TUGAS ================")
    print(f"Total Tugas       : {stats['total']}")
    print("Ringkasan Progress:")
    for status, jumlah in stats["per_progress"].items():
        print(f"  - {status}: {jumlah}")
    print("Ringkasan Prioritas:")
    for prio, jumlah in stats["per_prioritas"].items():
        print(f"  - {prio}: {jumlah}")

    print(f"\nDeadline Reminder (<= {tanggal_acuan}):")
    if mendekati:
        for t in mendekati:
            print(f"  ! {t}")
    else:
        print("  Tidak ada tugas yang mendekati deadline.")

    tampilkan_daftar_tugas(daftar_tugas, "Semua Tugas")


# =====================================================================
# CONTOH PENGGUNAAN (DEMO)
# =====================================================================
if __name__ == "__main__":
    tugas_saya: List[Task] = []

    # Tambah tugas (Fitur 1, 3, 4)
    tambah_tugas(tugas_saya, "Buat laporan PPL", "2026-12-19", "Sedang Dikerjakan", "Tinggi")
    tambah_tugas(tugas_saya, "Review PR tim", "2026-12-25", "Belum Dikerjakan", "Sedang")
    tambah_tugas(tugas_saya, "Bersihkan repo", "2026-12-18", "Selesai", "Rendah")

    # Edit tugas (Fitur 1 + Fitur 3/4)
    edit_tugas(tugas_saya, task_id=1, progress="Selesai", prioritas="Tinggi")

    # Hapus tugas contoh (dinonaktifkan agar terlihat di dashboard; aktifkan jika perlu)
    # hapus_tugas(tugas_saya, task_id=3)

    # Tampilkan dashboard (Fitur 2 + Fitur 5 + Daftar Tugas)
    tampilkan_dashboard(tugas_saya, tanggal_acuan="2026-12-20")
