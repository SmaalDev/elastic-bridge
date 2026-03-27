from util import ajustar_horario, formatar_minutos
from messages.disponibilidade import message_disponibilidade_active, message_disponibilidade_resolved
from messages.error import message_error_resolved, message_error_active

def message_build(alert):

    timestamp = alert["@timestamp"]
    alert_name = alert["alert_name"]
    category = alert["category"]
    impact = alert["impact"]
    service_name = alert["service_name"]
    severity = alert["severity"]
    message = alert["message"]
    status = alert["status"]
    id = alert["incident_id"]

    if "Disponibilidade de Serviço" in alert_name:
        if status == "active":
            return message_disponibilidade_active(
                ajustar_horario(timestamp),
                alert_name,
                category,
                impact,
                service_name,
                severity,
                message,
                id
            )
        else:
            return message_disponibilidade_resolved(
                alert_name,
                id,
                severity,
                ajustar_horario(timestamp),
                service_name,  
                category,   
                message,
                formatar_minutos(alert["duration"])
            )
    elif "Transação com erro" == alert_name:
        transactional_name = alert["transactional_name"]
        exception_type = alert["exception_type"]
        exception_message = alert["exception_message"]

        message_error_active(ajustar_horario(timestamp),
                alert_name,
                category,
                service_name,
                severity,
                message,
                id,
                transactional_name,
                exception_type)