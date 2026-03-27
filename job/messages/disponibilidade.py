from dotenv import load_dotenv
import os
load_dotenv()

ENVIROMENT = os.environ["ENVIROMENT"]

def message_disponibilidade_active(
    timestamp, alert_name, category, impact,
    service_name, severity, message, id
):
     return {
        "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
        "type": "AdaptiveCard",
        "version": "1.4",

        "body": [
            {
                "type": "TextBlock",
                "text": f"🚨 {message.upper()}",
                "size": "Large",
                "weight": "Bolder",
                "color": "Attention"
            },
            {
                "type": "ColumnSet",
                "separator": True,
                "columns": [
                    {
                        "type": "Column",
                        "width": "auto",
                        "items": [
                            {"type": "TextBlock", "text": "Incidente", "weight": "Bolder"},
                            {"type": "TextBlock", "text": "Serviço", "weight": "Bolder"},
                            {"type": "TextBlock", "text": "Severidade", "weight": "Bolder"},
                            {"type": "TextBlock", "text": "Categoria", "weight": "Bolder"},
                            {"type": "TextBlock", "text": "Horário", "weight": "Bolder"}
                        ]
                    },
                    {
                        "type": "Column",
                        "width": "stretch",
                        "items": [
                            {"type": "TextBlock", "text": id},
                            {"type": "TextBlock", "text": service_name},
                            {"type": "TextBlock", "text": severity},
                            {"type": "TextBlock", "text": category},
                            {"type": "TextBlock", "text": timestamp}
                        ]
                    }
                ]
            },
            {
                "type": "TextBlock",
                "text": f"Impacto potencial: {impact}",
                "wrap": True,
                "separator": True
            }
        ],

        "actions": [
            {
                "type": "Action.OpenUrl",
                "title": "🔎 Visualizar no Kibana",
                "url": "http://apist2:5601/app/dashboards#/view/74ab4730-1f51-11f1-8586-21866bf32d09?_g=(filters:!(),refreshInterval:(pause:!t,value:60000),time:(from:now%2Fd,to:now%2Fd))"
            }
        ]
    }
            

def message_disponibilidade_resolved(
    alert_name, id, severity, timestamp,
    service_name, category, message, duration
):
   
   return {
        "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
        "type": "AdaptiveCard",
        "version": "1.4",

        "body": [
            {
                "type": "TextBlock",
                "text": f"✅ {message.upper()}",
                "size": "Large",
                "weight": "Bolder",
                "color": "Good"
            },
            
            {
                "type": "ColumnSet",
                "separator": True,
                "columns": [
                    {
                        "type": "Column",
                        "width": "auto",
                        "items": [
                            {"type": "TextBlock", "text": "Incidente", "weight": "Bolder"},
                            {"type": "TextBlock", "text": "Serviço", "weight": "Bolder"},
                            {"type": "TextBlock", "text": "Severidade", "weight": "Bolder"},
                            {"type": "TextBlock", "text": "Categoria", "weight": "Bolder"},
                            {"type": "TextBlock", "text": "Horário", "weight": "Bolder"},
                            {"type": "TextBlock", "text": "MTTR", "weight": "Bolder"}
                        ]
                    },
                    {
                        "type": "Column",
                        "width": "stretch",
                        "items": [
                            {"type": "TextBlock", "text": id},
                            {"type": "TextBlock", "text": service_name},
                            {"type": "TextBlock", "text": severity},
                            {"type": "TextBlock", "text": category},
                            {"type": "TextBlock", "text": timestamp},
                            {"type": "TextBlock", "text": duration}
                        ]
                    }
                ]
            }
        ],

        "actions": [
            {
                "type": "Action.OpenUrl",
                "title": "🔎 Visualizar no Kibana",
                "url": "http://apist2:5601/app/dashboards#/view/74ab4730-1f51-11f1-8586-21866bf32d09?_g=(filters:!(),refreshInterval:(pause:!t,value:60000),time:(from:now%2Fd,to:now%2Fd))"
            }
        ]
    }
