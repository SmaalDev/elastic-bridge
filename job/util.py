from datetime import datetime, timedelta
import os

CHECKPOINT_FILE = "last_timestamp.txt"

def ajustar_horario(timestamp):

    dt = datetime.fromisoformat(timestamp.replace("Z", ""))

    dt = dt - timedelta(hours=3)

    return dt.strftime("%d/%m/%Y %H:%M:%S")

def formatar_minutos(minutos_totais):
    if minutos_totais is None:
        return "00:00:00"
    
    horas = int(minutos_totais // 60)
    minutos = int(minutos_totais % 60)
    segundos = int((minutos_totais * 60) % 60)
    
    return f"{horas:02d}:{minutos:02d}:{segundos:02d}"

def load_checkpoint():
    if os.path.exists(CHECKPOINT_FILE):
        with open(CHECKPOINT_FILE, "r") as f:
            return f.read().strip()
    return "now-5m"

def save_checkpoint(ts):
    with open(CHECKPOINT_FILE, "w") as f:
        f.write(ts)

