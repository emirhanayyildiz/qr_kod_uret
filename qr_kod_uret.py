from pathlib import Path


MAX_CONTENT_LENGTH = 2048


def generate_qr_code(content, output_path):
    """Create a PNG QR code from user-provided text or a URL."""
    if not isinstance(content, str) or not content.strip():
        raise ValueError("QR içeriği boş olamaz.")
    if len(content) > MAX_CONTENT_LENGTH:
        raise ValueError(f"İçerik en fazla {MAX_CONTENT_LENGTH} karakter olabilir.")

    try:
        import qrcode
    except ImportError as exc:
        raise RuntimeError("QR üretimi için 'pip install -r requirements.txt' komutunu çalıştırın.") from exc

    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )
    qr.add_data(content.strip())
    try:
        qr.make(fit=True)
    except qrcode.exceptions.DataOverflowError as exc:
        raise ValueError("İçerik tek bir QR koduna sığmıyor.") from exc
    image = qr.make_image(fill_color="black", back_color="white")
    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    image.save(destination, format="PNG")
    return destination


def run_app():
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk

    root = tk.Tk()
    root.title("QR Kod Üretici")
    root.geometry("500x260")

    ttk.Label(root, text="Metin veya URL").pack(anchor="w", padx=16, pady=(18, 4))
    content_input = tk.Text(root, height=4, wrap="word")
    content_input.pack(fill="x", padx=16)
    status = ttk.Label(root, text="QR kodu PNG olarak kaydedilir.")
    status.pack(padx=16, pady=10)

    def create_code():
        content = content_input.get("1.0", tk.END).strip()
        if not content:
            messagebox.showerror("Hata", "Önce bir metin veya URL girin.")
            return
        destination = filedialog.asksaveasfilename(
            title="QR kodunu kaydet",
            defaultextension=".png",
            filetypes=[("PNG görseli", "*.png")],
            initialfile="qr-kod.png",
        )
        if not destination:
            return
        try:
            path = generate_qr_code(content, destination)
            status.config(text=f"QR kod kaydedildi: {path.name}")
        except (OSError, ValueError, RuntimeError) as exc:
            messagebox.showerror("QR oluşturulamadı", str(exc))

    ttk.Button(root, text="QR Kod Oluştur", command=create_code).pack(pady=8)
    root.mainloop()


if __name__ == "__main__":
    run_app()
