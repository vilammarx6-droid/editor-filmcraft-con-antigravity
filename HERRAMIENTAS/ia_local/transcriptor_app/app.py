import os
import sys
import threading
import subprocess
from datetime import datetime
from pathlib import Path
import customtkinter as ctk
from tkinter import filedialog, messagebox

# Configuración visual moderna
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

AUDIO_EXTENSIONS = {".m4a", ".mp3", ".wav", ".aac", ".ogg", ".flac", ".wma"}
VIDEO_EXTENSIONS = {".mp4", ".mkv", ".mov", ".avi", ".webm", ".flv"}


def _format_srt_ts(seconds: float) -> str:
    ms_total = max(0, int(round(seconds * 1000)))
    hrs, rem = divmod(ms_total, 3_600_000)
    mins, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1000)
    return f"{hrs:02d}:{mins:02d}:{secs:02d},{ms:03d}"


class TranscriptorApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Conversor & Transcriptor AI - Marx")
        self.geometry("860x700")
        self.minsize(740, 560)

        self.selected_files = []
        self.is_processing = False

        self._build_ui()

    def _build_ui(self):
        # Título
        header_frame = ctk.CTkFrame(self, corner_radius=10)
        header_frame.pack(fill="x", padx=20, pady=(15, 10))

        title = ctk.CTkLabel(
            header_frame,
            text="🎙️ Conversor de Video a Audio & Transcriptor AI",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        title.pack(pady=(10, 2))

        subtitle = ctk.CTkLabel(
            header_frame,
            text="Extrae audios (.m4a) o transcribe audios y videos a texto (.txt) y subtítulos (.srt para FilmCraft) con Whisper AI local",
            font=ctk.CTkFont(size=12),
            text_color="gray75"
        )
        subtitle.pack(pady=(0, 10))

        # Opciones y configuración
        config_frame = ctk.CTkFrame(self, corner_radius=10)
        config_frame.pack(fill="x", padx=20, pady=5)

        # Destino
        lbl_dest = ctk.CTkLabel(config_frame, text="Carpeta de Salida:", font=ctk.CTkFont(weight="bold"))
        lbl_dest.grid(row=0, column=0, padx=15, pady=10, sticky="w")

        default_out = str(Path.home() / "OneDrive" / "Desktop" / "AUDIOS_SAMSUNG")
        if not os.path.exists(str(Path.home() / "OneDrive")):
            default_out = str(Path.home() / "Desktop" / "AUDIOS_SAMSUNG")

        self.out_dir_var = ctk.StringVar(value=default_out)
        self.entry_dest = ctk.CTkEntry(config_frame, textvariable=self.out_dir_var, width=440)
        self.entry_dest.grid(row=0, column=1, padx=5, pady=10, sticky="ew")

        btn_browse_dest = ctk.CTkButton(config_frame, text="Examinar...", width=100, command=self._choose_dest)
        btn_browse_dest.grid(row=0, column=2, padx=15, pady=10)

        # Modelo Whisper e Idioma
        lbl_whisper = ctk.CTkLabel(config_frame, text="Modelo IA:", font=ctk.CTkFont(weight="bold"))
        lbl_whisper.grid(row=1, column=0, padx=15, pady=(0, 10), sticky="w")

        self.model_var = ctk.StringVar(value="base")
        self.combo_model = ctk.CTkComboBox(
            config_frame,
            values=["tiny (muy rápido)", "base (equilibrado)", "small (buena precisión)", "medium (alta precisión)", "large-v3-turbo (máxima calidad)"],
            width=220
        )
        self.combo_model.set("base (equilibrado)")
        self.combo_model.grid(row=1, column=1, padx=5, pady=(0, 10), sticky="w")

        # Dispositivo de ejecución (GPU/CPU)
        self.device_var = ctk.StringVar(value="cuda")
        self.check_gpu = ctk.CTkCheckBox(config_frame, text="Usar GPU NVIDIA (RTX 3050)", variable=self.device_var, onvalue="cuda", offvalue="cpu")
        self.check_gpu.grid(row=1, column=2, padx=15, pady=(0, 10), sticky="w")

        # Botones para agregar archivos
        actions_frame = ctk.CTkFrame(self, fg_color="transparent")
        actions_frame.pack(fill="x", padx=20, pady=5)

        btn_add_files = ctk.CTkButton(actions_frame, text="➕ Agregar Videos o Audios", width=180, command=self._add_files)
        btn_add_files.pack(side="left", padx=(0, 10))

        btn_add_folder = ctk.CTkButton(actions_frame, text="📁 Agregar Carpeta", width=140, command=self._add_folder)
        btn_add_folder.pack(side="left", padx=(0, 10))

        btn_clear = ctk.CTkButton(actions_frame, text="🧹 Limpiar Lista", width=110, fg_color="#444", hover_color="#555", command=self._clear_files)
        btn_clear.pack(side="left")

        # Lista de archivos seleccionados
        self.file_listbox = ctk.CTkTextbox(self, height=130, font=ctk.CTkFont(family="Consolas", size=11))
        self.file_listbox.pack(fill="x", padx=20, pady=5)
        self.file_listbox.insert("end", "No hay archivos seleccionados. Agrega videos o audios para comenzar.")
        self.file_listbox.configure(state="disabled")

        # Barra de progreso y estado
        progress_frame = ctk.CTkFrame(self, corner_radius=10)
        progress_frame.pack(fill="x", padx=20, pady=5)

        self.lbl_status = ctk.CTkLabel(progress_frame, text="Listo para procesar.", font=ctk.CTkFont(weight="bold"))
        self.lbl_status.pack(pady=(8, 2), padx=15, anchor="w")

        self.progress_bar = ctk.CTkProgressBar(progress_frame)
        self.progress_bar.pack(fill="x", padx=15, pady=(0, 8))
        self.progress_bar.set(0)

        # 3 Botones de acción
        buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
        buttons_frame.pack(fill="x", padx=20, pady=10)

        self.btn_convert_only = ctk.CTkButton(
            buttons_frame,
            text="🎵 Solo Extraer Audio M4A\n(para Samsung)",
            height=44,
            font=ctk.CTkFont(size=12, weight="bold"),
            fg_color="#1f538d",
            hover_color="#14375e",
            command=lambda: self._start_process(mode="convert_only")
        )
        self.btn_convert_only.pack(side="left", expand=True, fill="x", padx=(0, 4))

        self.btn_transcribe_only = ctk.CTkButton(
            buttons_frame,
            text="⚡ Solo Transcribir con IA\n(genera .txt + .srt)",
            height=44,
            font=ctk.CTkFont(size=12, weight="bold"),
            fg_color="#d97706",
            hover_color="#b45309",
            command=lambda: self._start_process(mode="transcribe_only")
        )
        self.btn_transcribe_only.pack(side="left", expand=True, fill="x", padx=4)

        self.btn_both = ctk.CTkButton(
            buttons_frame,
            text="📝 Convertir Video + Transcribir\n(audio M4A + .txt + .srt)",
            height=44,
            font=ctk.CTkFont(size=12, weight="bold"),
            fg_color="#28a745",
            hover_color="#1e7e34",
            command=lambda: self._start_process(mode="both")
        )
        self.btn_both.pack(side="left", expand=True, fill="x", padx=(4, 0))

        # Consola de registro
        self.log_box = ctk.CTkTextbox(self, height=130, font=ctk.CTkFont(family="Consolas", size=10))
        self.log_box.pack(fill="both", expand=True, padx=20, pady=(5, 15))

    def _log(self, message):
        self.log_box.insert("end", f"{message}\n")
        self.log_box.see("end")

    def _choose_dest(self):
        dir_selected = filedialog.askdirectory(initialdir=self.out_dir_var.get())
        if dir_selected:
            self.out_dir_var.set(dir_selected)

    def _add_files(self):
        types = [
            ("Archivos Multimedia", "*.mp4 *.mkv *.mov *.avi *.webm *.flv *.m4a *.mp3 *.wav *.aac *.ogg"),
            ("Videos", "*.mp4 *.mkv *.mov *.avi *.webm *.flv"),
            ("Audios", "*.m4a *.mp3 *.wav *.aac *.ogg *.flac *.wma"),
            ("Todos los archivos", "*.*")
        ]
        files = filedialog.askopenfilenames(title="Seleccionar Videos o Audios", filetypes=types)
        if files:
            for f in files:
                if f not in self.selected_files:
                    self.selected_files.append(f)
            self._update_file_list()

    def _add_folder(self):
        dir_selected = filedialog.askdirectory(title="Seleccionar Carpeta con Archivos")
        if dir_selected:
            allowed = VIDEO_EXTENSIONS | AUDIO_EXTENSIONS
            for p in Path(dir_selected).glob("*.*"):
                if p.suffix.lower() in allowed and str(p) not in self.selected_files:
                    self.selected_files.append(str(p))
            self._update_file_list()

    def _clear_files(self):
        self.selected_files = []
        self._update_file_list()

    def _update_file_list(self):
        self.file_listbox.configure(state="normal")
        self.file_listbox.delete("1.0", "end")
        if not self.selected_files:
            self.file_listbox.insert("end", "No hay archivos seleccionados. Agrega videos o audios para comenzar.")
        else:
            for idx, f in enumerate(self.selected_files, 1):
                p = Path(f)
                size_mb = p.stat().st_size / (1024 * 1024)
                tag = "AUDIO" if p.suffix.lower() in AUDIO_EXTENSIONS else "VIDEO"
                self.file_listbox.insert("end", f"{idx}. [{tag} | {size_mb:.1f} MB] {p.name}\n")
        self.file_listbox.configure(state="disabled")

    def _start_process(self, mode):
        if not self.selected_files:
            messagebox.showwarning("Atención", "Por favor agrega al menos un archivo a la lista.")
            return

        if self.is_processing:
            return

        self.is_processing = True
        self.btn_convert_only.configure(state="disabled")
        self.btn_transcribe_only.configure(state="disabled")
        self.btn_both.configure(state="disabled")

        t = threading.Thread(target=self._run_worker, args=(mode,), daemon=True)
        t.start()

    def _run_worker(self, mode):
        out_dir = Path(self.out_dir_var.get())
        out_dir.mkdir(parents=True, exist_ok=True)

        total = len(self.selected_files)
        model_name = self.combo_model.get().split()[0]
        device = self.device_var.get()

        whisper_model = None
        if mode in ("both", "transcribe_only"):
            self.lbl_status.configure(text=f"Cargando modelo Whisper ({model_name}) en {device.upper()}...")
            self._log(f"[*] Cargando modelo Whisper AI '{model_name}' en {device.upper()}...")
            try:
                from faster_whisper import WhisperModel
                compute_type = "float16" if device == "cuda" else "int8"
                try:
                    whisper_model = WhisperModel(model_name, device=device, compute_type=compute_type)
                except Exception as cuda_err:
                    self._log(f"[!] Aviso con CUDA: {cuda_err}. Pasando a CPU...")
                    whisper_model = WhisperModel(model_name, device="cpu", compute_type="int8")
            except Exception as e:
                self._log(f"[ERROR] No se pudo cargar Whisper: {e}")
                self._finish_processing()
                return

        for idx, file_path in enumerate(self.selected_files, 1):
            src_file = Path(file_path)
            dt_created = datetime.fromtimestamp(src_file.stat().st_ctime)
            time_str = dt_created.strftime("%Y-%m-%d_%H-%M-%S")
            is_audio = src_file.suffix.lower() in AUDIO_EXTENSIONS

            self._log(f"\n--- Procesando [{idx}/{total}]: {src_file.name} ---")

            if is_audio:
                audio_to_transcribe = src_file
                txt_out = out_dir / f"Transcripcion_{src_file.stem}.txt"
                srt_out = out_dir / f"Subtitulos_{src_file.stem}.srt"
                self._log("[*] Archivo de audio detectado directamente.")
            else:
                audio_to_transcribe = out_dir / f"Audio_{time_str}.m4a"
                txt_out = out_dir / f"Transcripcion_{time_str}.txt"
                srt_out = out_dir / f"Subtitulos_{time_str}.srt"

                if mode in ("convert_only", "both"):
                    self.lbl_status.configure(text=f"[{idx}/{total}] Extrayendo audio: {src_file.name}")
                    cmd = ["ffmpeg", "-i", str(src_file), "-vn", "-c:a", "copy", "-y", str(audio_to_transcribe)]
                    try:
                        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
                        self._log(f"[OK] Audio guardado: {audio_to_transcribe.name}")
                    except Exception:
                        try:
                            cmd_reenc = ["ffmpeg", "-i", str(src_file), "-vn", "-c:a", "aac", "-b:a", "128k", "-y", str(audio_to_transcribe)]
                            subprocess.run(cmd_reenc, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
                            self._log(f"[OK] Audio recodificado: {audio_to_transcribe.name}")
                        except Exception as e2:
                            self._log(f"[ERROR] Falló la extracción de audio: {e2}")
                            continue
                elif not audio_to_transcribe.exists():
                    audio_to_transcribe = src_file

            if mode in ("both", "transcribe_only") and whisper_model:
                self.lbl_status.configure(text=f"[{idx}/{total}] Transcribiendo con IA: {audio_to_transcribe.name}")
                self._log(f"[*] Transcribiendo '{audio_to_transcribe.name}'...")
                try:
                    segments_iter, info = whisper_model.transcribe(
                        str(audio_to_transcribe),
                        beam_size=5,
                        language="es",
                        vad_filter=True
                    )
                    segments = list(segments_iter)
                    self._log(f"[*] Idioma detectado: {info.language} | Duración: {info.duration / 60:.1f} min")

                    with open(txt_out, "w", encoding="utf-8") as f_txt, open(srt_out, "w", encoding="utf-8") as f_srt:
                        f_txt.write(f"TRANSCRIPCIÓN: {src_file.name}\n")
                        f_txt.write(f"Fecha original: {dt_created.strftime('%Y-%m-%d %H:%M:%S')}\n")
                        f_txt.write(f"Duración: {info.duration / 60:.1f} minutos\n")
                        f_txt.write("=" * 60 + "\n\n")

                        for seg_idx, seg in enumerate(segments, 1):
                            clean_txt = seg.text.strip()
                            if not clean_txt:
                                continue
                            m_start, s_start = divmod(int(seg.start), 60)
                            m_end, s_end = divmod(int(seg.end), 60)
                            timestamp_lbl = f"[{m_start:02d}:{s_start:02d} -> {m_end:02d}:{s_end:02d}]"
                            f_txt.write(f"{timestamp_lbl} {clean_txt}\n")
                            f_srt.write(f"{seg_idx}\n{_format_srt_ts(seg.start)} --> {_format_srt_ts(seg.end)}\n{clean_txt}\n\n")

                    self._log(f"[ÉXITO] Guardado: {txt_out.name} y {srt_out.name}")
                except Exception as tr_err:
                    self._log(f"[ERROR] Error al transcribir: {tr_err}")

            self.progress_bar.set(idx / total)

        self._finish_processing()
        self.lbl_status.configure(text="¡Completado con éxito!")
        self._log("\n🎉 ¡Proceso terminado para todos los archivos!")

        try:
            subprocess.Popen(["explorer.exe", str(out_dir)])
        except Exception:
            pass

        messagebox.showinfo("Proceso Terminado", f"Se procesaron {total} archivos.\nRevisa la carpeta: {out_dir}")

    def _finish_processing(self):
        self.is_processing = False
        self.btn_convert_only.configure(state="normal")
        self.btn_transcribe_only.configure(state="normal")
        self.btn_both.configure(state="normal")


if __name__ == "__main__":
    app = TranscriptorApp()
    app.mainloop()
