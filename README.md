# e-KYC & Fintech AI Compliance Sandbox (UU P2SK)

Sandbox audit kepatuhan **e-KYC & Fintech AI** berbasis **Python (stdlib-only)** dan **TypeScript / Next.js 15** untuk mengevaluasi ketahanan anti-spoofing biometrik, transparansi algoritmik, dan tata kelola siber sesuai kerangka amandemen **UU P2SK Indonesia**.

## Fitur Utama / Key Features

- **Evaluasi Ketahanan e-KYC & PAD/Deepfake**: Memeriksa ambang batas FAR (<= 1%), FRR (<= 5%), dan Deepfake/PAD Attack Pass Rate (<= 2%).
- **Audit Transparansi Algoritmik & Human-in-the-Loop**: Memverifikasi ketersediaan *model card* / *reason codes* serta SLA eskalasi *human override* (<= 24 jam).
- **Checklist Tata Kelola Siber UU P2SK**: Enkripsi template biometrik, pelaporan insiden siber 24 jam, residensi data Indonesia, penetration test independen, dan jejak audit persetujuan nasabah.
- **Risk Score & Laporan Markdown**: Menghasilkan skor risiko (0–100), status kesiapan (`compliant`, `conditional`, `non_compliant`), serta laporan audit Markdown melalui CLI.
- **Next.js Compliance Sandbox UI & API**: Dashboard di `src/app/page.tsx` dan endpoint `src/app/api/compliance/route.ts`.

## Penggunaan / Usage

### CLI
```bash
python -m p2sk_sandbox.cli --format markdown
```

### Unit Tests
```bash
python -m unittest discover -s tests -v
```

### Next.js Dashboard (Opsional)
```bash
npm install
npm run dev
```

## Lisensi
MIT License — Copyright (c) 2026 Muhammad Naza Firmansyah
