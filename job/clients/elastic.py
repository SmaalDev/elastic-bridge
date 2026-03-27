from elasticsearch import Elasticsearch
from dotenv import load_dotenv
from datetime import datetime
import os
load_dotenv()

ELASTIC_URL = os.environ["ELASTIC_URL"]
API_KEY = os.environ["API_KEY"]
INDEX = os.environ["INDEX"]

es = Elasticsearch(
    ELASTIC_URL,
    api_key=API_KEY,
    verify_certs=False
)

def search_alerts(last_ts):
    return es.search(
        index=INDEX,
        size=50,
        sort=["@timestamp:asc"],
        query={
            "range": {
                "@timestamp": {
                    "gt": last_ts
                }
            }
        }
    )

def calcular_tempo_resolucao(incident_id):
    try:
        res = es.search(
            index=INDEX,
            size=10,
            query={
                "match": {
                    "incident_id": incident_id
                }
            }
        )
        
        hits = res.get("hits", {}).get("hits", [])
        
        active_ts = None
        resolved_ts = None

        for hit in hits:
            doc = hit["_source"]
            status = doc.get("status")
            timestamp = doc.get("@timestamp")

            if status == "active" and timestamp:
                active_ts = datetime.fromisoformat(timestamp.replace("Z", ""))
            elif status == "resolved" and timestamp:
                resolved_ts = datetime.fromisoformat(timestamp.replace("Z", ""))

        if active_ts and resolved_ts:
            diferenca = resolved_ts - active_ts
            minutos = diferenca.total_seconds() / 60
            return minutos
        else:
            print(f"Faltando status 'active' ou 'resolved' para o incidente {incident_id}.")
            return None

    except Exception as e:
        print(f"Erro ao buscar ou calcular o tempo do incidente {incident_id}: {e}")
        return None

def update_duration(incident_id):

    duration = calcular_tempo_resolucao(incident_id)
    
    if duration is None:
        print(f"Update cancelado para {incident_id}: duração não pôde ser calculada.")
        return

    try:
        es.update_by_query(
            index=INDEX,
            query={
                "bool": {
                    "must": [
                        {"match": {"incident_id": incident_id}},
                        {"match": {"status": "resolved"}}
                    ]
                }
            },
            script={
                "source": "ctx._source.duration = params.duration", 
                "params": {
                    "duration": round(duration, 2)
                }
            }
        )
        print(f"Duração de {round(duration, 2)} min atualizada para o incidente {incident_id}.")
        
    except Exception as e:
        print(f"Erro ao atualizar a duração do incidente {incident_id}: {e}")

def update_index_active(incident_id):

    try:
        es.update_by_query(
            index=INDEX,
            query={
                "bool": {
                    "must": [
                        {"match": {"incident_id": incident_id}},
                        {"match": {"status": "active"}}
                    ]
                }
            },
            script={
                "source": "ctx._source.resolved = params.resolved", 
                "params": {
                    "resolved": True
                }
            }
        )
        print(f"Campo resolved atualizado.")
        
    except Exception as e:
        print(f"Erro ao atualizar o campo resolved do incidente {incident_id}: {e}")
