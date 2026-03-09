from rasa_sdk import Action
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.types import DomainDict
from rasa_sdk.interfaces import Tracker
import json
import random

class ActionGiveQuote(Action):

    def name(self) -> str:
        return "action_give_quote"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: DomainDict):

        with open("quotes.json", "r") as file:
            quotes = json.load(file)

        intent = tracker.latest_message["intent"]["name"]

        if intent in quotes:
            selected_quote = random.choice(quotes[intent])
        else:
            selected_quote = "Sorry, I don't have quotes for that category."

        dispatcher.utter_message(text=selected_quote)

        return []