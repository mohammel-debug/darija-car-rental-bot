import re
from datetime import datetime
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet


def is_valid_date(date_str):
    try:
        datetime.strptime(date_str, "%d/%m/%Y")
        return True
    except ValueError:
        return False


def is_valid_dni(dni):
    return bool(re.match(r'^\d{8}[A-Z]$', dni))


class ActionValidateFechaNacimiento(Action):
    def name(self):
        return "action_validate_fecha_nacimiento"

    async def run(self, dispatcher, tracker, domain):
        fecha = tracker.get_slot("fecha_nacimiento") or ""

        if not is_valid_date(fecha):
            dispatcher.utter_message(response="utter_ask_fecha_nacimiento_retry")
            return [SlotSet("fecha_nac_valida", False), SlotSet("es_menor_edad", False)]

        date = datetime.strptime(fecha, "%d/%m/%Y")
        today = datetime.today()

        if date.year < 1900 or date >= today:
            dispatcher.utter_message(response="utter_ask_fecha_nacimiento_retry")
            return [SlotSet("fecha_nac_valida", False), SlotSet("es_menor_edad", False)]

        age = today.year - date.year - ((today.month, today.day) < (date.month, date.day))

        if age < 18:
            return [SlotSet("fecha_nac_valida", True), SlotSet("es_menor_edad", True)]

        return [SlotSet("fecha_nac_valida", True), SlotSet("es_menor_edad", False)]


class ActionValidateMatricula(Action):
    def name(self):
        return "action_validate_matricula"

    async def run(self, dispatcher, tracker, domain):
        matricula = tracker.get_slot("matricula_coche") or ""
        valid = bool(re.match(r'^\d{4}[A-Z]{3}$', matricula))
        if not valid:
            dispatcher.utter_message(response="utter_ask_matricula_coche_retry")
        return [SlotSet("matricula_valida", valid)]


class ActionValidateAnoCompra(Action):
    def name(self):
        return "action_validate_ano_compra"

    async def run(self, dispatcher, tracker, domain):
        ano = str(tracker.get_slot("ano_compra") or "").strip()
        try:
            year = int(ano)
            valid = len(ano) == 4 and 1900 <= year <= 2026
        except ValueError:
            valid = False
        if not valid:
            dispatcher.utter_message(response="utter_ask_ano_compra_retry")
        return [SlotSet("ano_compra_valido", valid)]


class ActionValidateFechaInicio(Action):
    def name(self):
        return "action_validate_fecha_inicio"

    async def run(self, dispatcher, tracker, domain):
        fecha = tracker.get_slot("fecha_inicio") or ""

        if not is_valid_date(fecha):
            dispatcher.utter_message(response="utter_ask_fecha_inicio_retry")
            return [SlotSet("fecha_inicio_valida", False)]

        date = datetime.strptime(fecha, "%d/%m/%Y")
        today = datetime.today()

        if date < today:
            dispatcher.utter_message(response="utter_ask_fecha_inicio_retry")
            return [SlotSet("fecha_inicio_valida", False)]

        return [SlotSet("fecha_inicio_valida", True)]


class ActionValidateDni(Action):
    def name(self):
        return "action_validate_dni"

    async def run(self, dispatcher, tracker, domain):
        dni = tracker.get_slot("dni_usuario") or ""
        valid = is_valid_dni(dni)
        if not valid:
            dispatcher.utter_message(response="utter_ask_dni_usuario_retry")
        return [SlotSet("dni_valido", valid)]


class ActionValidateTelefono(Action):
    def name(self):
        return "action_validate_telefono"

    async def run(self, dispatcher, tracker, domain):
        tel = tracker.get_slot("telefono_usuario") or ""
        valid = len(tel) == 9 and tel.isdigit()
        if not valid:
            dispatcher.utter_message(response="utter_ask_telefono_usuario_retry")
        return [SlotSet("telefono_valido", valid)]


class ActionValidateDniTitular(Action):
    def name(self):
        return "action_validate_dni_titular"

    async def run(self, dispatcher, tracker, domain):
        dni = tracker.get_slot("dni_titular") or ""
        valid = is_valid_dni(dni)
        if not valid:
            dispatcher.utter_message(response="utter_ask_dni_titular_retry")
        return [SlotSet("dni_titular_valido", valid)]

