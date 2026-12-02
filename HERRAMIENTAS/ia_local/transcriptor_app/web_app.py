import os
import subprocess
from datetime import datetime
from pathlib import Path
import gradio as gr
from faster_whisper import WhisperModel

AUDIO_EXTENSIONS = {".m4a", ".mp3", ".wav", ".aac", ".ogg", ".flac", ".wma"}
VIDEO_EXTENSIONS = {".mp4", ".mkv", ".mov", ".avi", ".webm", ".flv"}

loaded_models = {}


def _format_srt_ts(seconds: float) -> str:
    ms_total = max(0, int(round(seconds * 1000)))
    hrs, rem = divmod(ms_total, 3_600_000)
    mins, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1000)
    return f"{hrs:02d}:{mins:02d}:{secs:02d},{ms:03d}"


def get_whisper_model(model_name, use_gpu):
    device = "cuda" if use_gpu else "cpu"
    compute_type = "float16" if use_gpu else "int8"
    key = (model_name, device, compute_type)
    if key not in loaded_models:
        try:
            loaded_models[key] = WhisperModel(model_name, device=device, compute_type=compute_type)
        except Exception:
            loaded_models[key] = WhisperModel(model_name, device="cpu", compute_type="int8")
    return loaded_models[key]


def process_files(files, mode, model_name, use_gpu, custom_output_dir):
    if not files:
        return "⚠️ No seleccionaste ningún archivo.", []

    if custom_output_dir and os.path.exists(custom_output_dir):
        out_dir = Path(custom_output_dir)
    else:
        out_dir = Path.home() / "OneDrive" / "Desktop" / "AUDIOS_SAMSUNG"
        if not os.path.exists(str(Path.home() / "OneDrive")):
            out_dir = Path.home() / "Desktop" / "AUDIOS_SAMSUNG"

    out_dir.mkdir(parents=True, exist_ok=True)

    logs = []
    generated_files = []
    total = len(files)

    clean_model_name = model_name.split()[0]
    whisper_model = None
    if mode in ("both", "transcribe_only"):
        logs.append(f"[*] Cargando modelo IA '{clean_model_name}' (GPU: {use_gpu})...")
        whisper_model = get_whisper_model(clean_model_name, use_gpu)

    for idx, f in enumerate(files, 1):
        src_path = Path(f.name if hasattr(f, "name") else f)
        original_name = getattr(f, "orig_name", src_path.name)
        dt_created = datetime.fromtimestamp(src_path.stat().st_ctime)
        time_str = dt_created.strftime("%Y-%m-%d_%H-%M-%S")
        is_audio = src_path.suffix.lower() in AUDIO_EXTENSIONS

        logs.append(f"\n[{idx}/{total}] Procesando: {original_name}")

        if is_audio:
            audio_to_transcribe = src_path
            txt_out = out_dir / f"Transcripcion_{Path(original_name).stem}.txt"
            srt_out = out_dir / f"Subtitulos_{Path(original_name).stem}.srt"
            logs.append("  → Archivo de audio listo para transcripción.")
        else:
            audio_to_transcribe = out_dir / f"Audio_{time_str}.m4a"
            txt_out = out_dir / f"Transcripcion_{time_str}.txt"
            srt_out = out_dir / f"Subtitulos_{time_str}.srt"

            if mode in ("convert_only", "both"):
                cmd = ["ffmpeg", "-i", str(src_path), "-vn", "-c:a", "copy", "-y", str(audio_to_transcribe)]
                try:
                    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
                    logs.append(f"  [OK] Audio M4A extraído: {audio_to_transcribe.name}")
                    generated_files.append(str(audio_to_transcribe))
                except Exception:
                    cmd_reenc = ["ffmpeg", "-i", str(src_path), "-vn", "-c:a", "aac", "-b:a", "128k", "-y", str(audio_to_transcribe)]
                    subprocess.run(cmd_reenc, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
                    logs.append(f"  [OK] Audio M4A recodificado: {audio_to_transcribe.name}")
                    generated_files.append(str(audio_to_transcribe))
            else:
                audio_to_transcribe = src_path

        if mode in ("both", "transcribe_only") and whisper_model:
            logs.append("  [*] Transcribiendo audio con IA...")
            try:
                segments_iter, info = whisper_model.transcribe(
                    str(audio_to_transcribe),
                    beam_size=5,
                    language="es",
                    vad_filter=True
                )
                segments = list(segments_iter)
                with open(txt_out, "w", encoding="utf-8") as f_txt, open(srt_out, "w", encoding="utf-8") as f_srt:
                    f_txt.write(f"TRANSCRIPCIÓN: {original_name}\n")
                    f_txt.write(f"Fecha: {dt_created.strftime('%Y-%m-%d %H:%M:%S')}\n")
                    f_txt.write(f"Duración: {info.duration / 60:.1f} minutos\n")
                    f_txt.write("=" * 60 + "\n\n")

                    for seg_idx, seg in enumerate(segments, 1):
                        clean_txt = seg.text.strip()
                        if not clean_txt:
                            continue
                        m_start, s_start = divmod(int(seg.start), 60)
                        m_end, s_end = divmod(int(seg.end), 60)
                        f_txt.write(f"[{m_start:02d}:{s_start:02d} -> {m_end:02d}:{s_end:02d}] {clean_txt}\n")
                        f_srt.write(f"{seg_idx}\n{_format_srt_ts(seg.start)} --> {_format_srt_ts(seg.end)}\n{clean_txt}\n\n")

                logs.append(f"  [ÉXITO] Guardado: {txt_out.name} y {srt_out.name}")
                generated_files.extend([str(txt_out), str(srt_out)])
            except Exception as e:
                logs.append(f"  [ERROR] Falló transcripción: {e}")

    logs.append(f"\n🎉 ¡Proceso finalizado! Archivos guardados en: {out_dir}")
    return "\n".join(logs), generated_files


with gr.Blocks(title="Transcriptor AI - Marx") as demo:
    gr.Markdown("# 🎙️ Conversor de Video a Audio & Transcriptor AI\nExtrae audios (.m4a) o transcribe directamente audios y videos a texto (`.txt`) y subtítulos (`.srt` para FilmCraft) con IA local.")

    with gr.Row():
        with gr.Column(scale=1):
            files_input = gr.File(
                label="📁 Arrastra o Selecciona Videos / Audios",
                file_count="multiple",
                file_types=["video", "audio", ".mp4", ".m4a", ".mp3", ".wav", ".mkv", ".webm"]
            )

            mode_radio = gr.Radio(
                label="¿Qué deseas hacer?",
                choices=[
                    ("⚡ Solo Transcribir con IA (genera .txt + .srt)", "transcribe_only"),
                    ("🎵 Solo Extraer Audio M4A (para Samsung)", "convert_only"),
                    ("📝 Convertir Video + Transcribir (M4A + .txt + .srt)", "both")
                ],
                value="transcribe_only"
            )

            with gr.Accordion("⚙️ Opciones avanzadas", open=False):
                model_dropdown = gr.Dropdown(
                    label="Modelo Whisper AI",
                    choices=["tiny (ultra rápido)", "base (equilibrado)", "small (buena precisión)", "medium (alta precisión)", "large-v3-turbo (máxima calidad)"],
                    value="base (equilibrado)"
                )
                use_gpu_check = gr.Checkbox(label="Usar Tarjeta Gráfica NVIDIA (RTX 3050)", value=True)
                default_dir = str(Path.home() / "OneDrive" / "Desktop" / "AUDIOS_SAMSUNG")
                out_dir_text = gr.Textbox(label="Carpeta donde guardar los resultados", value=default_dir)

            btn_process = gr.Button("🚀 Iniciar Proceso", variant="primary", size="lg")

        with gr.Column(scale=1):
            log_output = gr.Textbox(label="📋 Registro en tiempo real", lines=15)
            result_files = gr.File(label="📥 Archivos generados (para descargar o abrir)")

    btn_process.click(
        fn=process_files,
        inputs=[files_input, mode_radio, model_dropdown, use_gpu_check, out_dir_text],
        outputs=[log_output, result_files]
    )

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7860, inbrowser=False)
