def message_error_active(
    timestamp, category,service_name, severity, message, 
    id, transactional_name, exception_type
):
     return {
        "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
        "type": "AdaptiveCard",
        "version": "1.4",

        "body": [
            {
                "type": "TextBlock",
                "text": f"⚠️ {message.upper()}",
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
                            {"type": "TextBlock", "text": "Horário", "weight": "Bolder"},
                            {"type": "TextBlock", "text": "Transação", "weight": "Bolder"},
                            {"type": "TextBlock", "text": "Exceção", "weight": "Bolder"}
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
                            {"type": "TextBlock", "text": transactional_name},
                            {"type": "TextBlock", "text": exception_type}
                        ]
                    }
                ]
            }
        ],

        "actions": [
            {
                "type": "Action.OpenUrl",
                "title": "🔎 Visualizar no Kibana",
                "url": "http://apist2:5601/app/apm/services/token/overview?comparisonEnabled=true&environment=hom&kuery=&latencyAggregationType=avg&offset=2647882334ms&rangeFrom=now-30d%2Fd&rangeTo=now&serviceGroup=&transactionType=request"
            }
        ]
    }
            

def message_error_resolved(
    timestamp, category,service_name, severity, message, 
    id, transactional_name, exception_type
):
   
   return {
        "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
        "type": "AdaptiveCard",
        "version": "1.4",

        "body": [
            {
                "type": "TextBlock",
                "text": f"⚠️ {message.upper()}",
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
                            {"type": "TextBlock", "text": "Horário", "weight": "Bolder"},
                            {"type": "TextBlock", "text": "Transação", "weight": "Bolder"},
                            {"type": "TextBlock", "text": "Exceção", "weight": "Bolder"}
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
                            {"type": "TextBlock", "text": transactional_name},
                            {"type": "TextBlock", "text": exception_type}
                        ]
                    }
                ]
            }
        ],

        "actions": [
            {
                "type": "Action.OpenUrl",
                "title": "🔎 Visualizar no Kibana",
                "url": f"http://apist2:5601/app/apm/services/api-beneficiario/overview?comparisonEnabled=true&environment=ENVIRONMENT_ALL&kuery=&latencyAggregationType=avg&offset=1d&rangeFrom=now%2Fd&rangeTo=now%2Fd&serviceGroup=&transactionType=request"
            }
        ]
    }