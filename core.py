import json

from dotenv import dotenv_values
from google import genai
from google.genai import errors, types


STATUS_KENDALA = ["Ada", "Tidak Ada", "Tidak Diketahui"]

KOLOM_LAPORAN = {
    "nama_kegiatan_atau_divisi": {"type": "string"},
    "ringkasan_progres": {"type": "string"},
    "status_kendala": {"type": "string", "enum": STATUS_KENDALA},
    "kebutuhan_tindak_lanjut": {"type": "string"},
}

SYSTEM_PROMPT = """
Anda membantu pengurus inti UKM merekap satu laporan kegiatan.
Ambil informasi hanya dari teks laporan yang diberikan.

- nama_kegiatan_atau_divisi: tulis nama kegiatan atau divisi yang disebutkan.
- ringkasan_progres: ringkas pekerjaan yang sudah atau sedang dilakukan.
- status_kendala: pilih "Ada" jika ada hambatan, "Tidak Ada" jika pelapor
  secara jelas menyatakan tidak ada hambatan, atau "Tidak Diketahui"
  jika laporan tidak memberikan informasi tentang kendala.
- kebutuhan_tindak_lanjut: tulis tindakan berikutnya atau bantuan yang
  disebutkan dalam laporan.

Isi informasi yang tidak tersedia dengan "Tidak Diketahui".
Jangan mengarang kendala, rincian anggaran, tenggat, atau tindak lanjut.
Bedakan rencana dari pekerjaan yang sudah selesai.
Keluarkan JSON murni. Pengurus inti akan meninjau hasilnya.
"""


def analisis_laporan(teks: str) -> dict:
    if not teks.strip():
        raise ValueError("Laporan masih kosong.")

    pengaturan = dotenv_values(".env")
    api_key = pengaturan.get("GEMINI_API_KEY")
    model = pengaturan.get("GEMINI_MODEL")
    if not api_key or not model:
        raise ValueError("Periksa GEMINI_API_KEY dan GEMINI_MODEL di file .env.")

    with genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(timeout=30_000),
    ) as client:
        respons = client.models.generate_content(
            model=model,
            contents=teks,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                response_mime_type="application/json",
                response_schema={
                    "type": "object",
                    "properties": KOLOM_LAPORAN,
                    "required": list(KOLOM_LAPORAN),
                },
            ),
        )

    hasil = json.loads(respons.text or "")
    if not isinstance(hasil, dict) or set(hasil) != set(KOLOM_LAPORAN):
        raise ValueError("Kolom hasil belum sesuai dengan skema Kelompok 4.")

    for kolom in KOLOM_LAPORAN:
        if not isinstance(hasil[kolom], str) or not hasil[kolom].strip():
            raise ValueError(f"Kolom {kolom} harus berisi teks.")

    if hasil["status_kendala"] not in STATUS_KENDALA:
        raise ValueError("Status kendala di luar tiga pilihan yang diizinkan.")

    return hasil


if __name__ == "__main__":
    laporan = input("Masukkan laporan kegiatan UKM:\n> ")
    try:
        rekap = analisis_laporan(laporan)
        print(json.dumps(rekap, indent=2, ensure_ascii=False))
    except json.JSONDecodeError:
        print("Hasil dari AI gagal dibaca sebagai JSON.")
    except errors.APIError as error:
        print(f"Permintaan Gemini gagal ({error.code}): {error.message}")
    except ValueError as error:
        print(error)