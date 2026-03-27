from clients.elastic import search_alerts, update_duration, calcular_tempo_resolucao, update_index_active
from clients.teams import send_to_teams
from util import save_checkpoint, load_checkpoint
import time
import traceback

def check_alerts():

    last_ts = load_checkpoint()

    response = search_alerts(last_ts)

    hits = response["hits"]["hits"]

    if not hits:
        return

    for hit in hits:
        alert = hit["_source"]

        if alert["status"] != "active":
            update_index_active(alert["incident_id"])
            duration = calcular_tempo_resolucao(alert["incident_id"])
            alert["duration"] = duration

        send_to_teams(alert)

        update_duration(alert["incident_id"])

        last_ts = alert["@timestamp"]

        time.sleep(1)

    save_checkpoint(last_ts)

while True:
    try:
        check_alerts(); 
    except Exception as e:
        print(f'Erro {e}')
        traceback.print_exc()
    time.sleep(30)
