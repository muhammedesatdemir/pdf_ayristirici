#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PDF Sayfa Ayırma Aracı

Bu araç, PDF dosyalarından belirli sayfa aralıklarını çıkararak 
yeni PDF dosyaları oluşturur.

Kullanım:
    python pdf_splitter.py
"""

import os
import shutil
from tkinter import Tk, Label, Entry, Button, filedialog, StringVar, IntVar, messagebox, DISABLED, NORMAL
from PyPDF2 import PdfReader, PdfWriter

class PDFSplitterGUI:
    def __init__(self, master):
        self.master = master
        master.title("PDF Sayfa Ayırıcı")
        master.geometry("450x360")
        master.resizable(False, False)

        self.pdf_path = StringVar()
        self.start_page = IntVar()
        self.end_page = IntVar()
        self.status = StringVar()
        self.output_file = StringVar()
        self.output_path = None

        Label(master, text="PDF Dosyası Seç:").pack(anchor="w", padx=20, pady=(20, 0))
        row1 = Button(master, text="PDF Seç", command=self.select_pdf)
        row1.pack(anchor="w", padx=20, pady=2)
        self.path_label = Label(master, textvariable=self.pdf_path, fg="blue")
        self.path_label.pack(anchor="w", padx=20, pady=(0, 10))

        Label(master, text="Başlangıç Sayfası:").pack(anchor="w", padx=20)
        self.start_entry = Entry(master, textvariable=self.start_page, width=10)
        self.start_entry.pack(anchor="w", padx=20, pady=2)

        Label(master, text="Bitiş Sayfası:").pack(anchor="w", padx=20)
        self.end_entry = Entry(master, textvariable=self.end_page, width=10)
        self.end_entry.pack(anchor="w", padx=20, pady=2)

        self.split_btn = Button(master, text="PDF'yi Ayır", command=self.split_pdf, width=20, bg="#4CAF50", fg="white")
        self.split_btn.pack(pady=(15, 5))
        self.clear_btn = Button(master, text="Temizle", command=self.clear, width=20, bg="#f44336", fg="white")
        self.clear_btn.pack(pady=2)

        self.status_label = Label(master, textvariable=self.status, fg="green")
        self.status_label.pack(pady=(10, 0))
        self.output_label = Label(master, textvariable=self.output_file, fg="blue")
        self.output_label.pack()

        self.download_btn = Button(master, text="İndir", command=self.download_pdf, width=20, bg="#2196F3", fg="white", state=DISABLED)
        self.download_btn.pack(pady=(5, 0))

    def select_pdf(self):
        path = filedialog.askopenfilename(title="Bir PDF dosyası seçin", filetypes=[("PDF dosyaları", "*.pdf")])
        if path:
            self.pdf_path.set(path)
            self.status.set("")
            self.output_file.set("")
            self.download_btn.config(state=DISABLED)
            self.output_path = None

    def split_pdf(self):
        file_path = self.pdf_path.get()
        try:
            start = int(self.start_entry.get())
            end = int(self.end_entry.get())
        except ValueError:
            self.status.set("Lütfen geçerli sayfa numaraları girin!")
            self.status_label.config(fg="red")
            self.download_btn.config(state=DISABLED)
            return

        if not file_path or not os.path.isfile(file_path):
            self.status.set("Lütfen bir PDF dosyası seçin!")
            self.status_label.config(fg="red")
            self.download_btn.config(state=DISABLED)
            return
        if not file_path.lower().endswith('.pdf'):
            self.status.set("Seçilen dosya PDF değil!")
            self.status_label.config(fg="red")
            self.download_btn.config(state=DISABLED)
            return
        if start <= 0 or end <= 0 or end < start:
            self.status.set("Sayfa aralığı geçersiz!")
            self.status_label.config(fg="red")
            self.download_btn.config(state=DISABLED)
            return
        try:
            with open(file_path, 'rb') as f:
                reader = PdfReader(f)
                total = len(reader.pages)
                if start > total or end > total:
                    self.status.set(f"PDF {total} sayfa, aralık fazla!")
                    self.status_label.config(fg="red")
                    self.download_btn.config(state=DISABLED)
                    return
                writer = PdfWriter()
                for i in range(start-1, end):
                    writer.add_page(reader.pages[i])
                outname = f"ayiklanmis_sayfalar_{start}_{end}.pdf"
                with open(outname, 'wb') as out:
                    writer.write(out)
                self.status.set("PDF başarıyla ayrıldı!")
                self.status_label.config(fg="green")
                self.output_file.set(f"Çıktı: {os.path.abspath(outname)}")
                self.output_path = os.path.abspath(outname)
                self.download_btn.config(state=NORMAL)
        except Exception as e:
            self.status.set(f"Hata: {str(e)}")
            self.status_label.config(fg="red")
            self.download_btn.config(state=DISABLED)

    def download_pdf(self):
        if not self.output_path or not os.path.isfile(self.output_path):
            messagebox.showerror("Hata", "Önce bir PDF ayırın!")
            return
        save_path = filedialog.asksaveasfilename(
            title="PDF'yi Kaydet",
            defaultextension=".pdf",
            filetypes=[("PDF dosyaları", "*.pdf")],
            initialfile=os.path.basename(self.output_path)
        )
        if save_path:
            try:
                shutil.copy2(self.output_path, save_path)
                messagebox.showinfo("Başarılı", f"PDF başarıyla kaydedildi:\n{save_path}")
            except Exception as e:
                messagebox.showerror("Hata", f"Kaydetme hatası: {str(e)}")

    def clear(self):
        self.pdf_path.set("")
        self.start_page.set(0)
        self.end_page.set(0)
        self.status.set("")
        self.output_file.set("")
        self.download_btn.config(state=DISABLED)
        self.output_path = None


def main():
    root = Tk()
    app = PDFSplitterGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main() 