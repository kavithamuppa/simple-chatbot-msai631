# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License.

from botbuilder.core import ActivityHandler, MessageFactory, TurnContext
from botbuilder.schema import ChannelAccount
from datetime import datetime


class EchoBot(ActivityHandler):
    async def on_members_added_activity(
        self, members_added: [ChannelAccount], turn_context: TurnContext
    ):
        for member in members_added:
            if member.id != turn_context.activity.recipient.id:
                await turn_context.send_activity("Hello and welcome!")

    async def on_message_activity(self, turn_context: TurnContext):
        user_input = turn_context.activity.text.lower()

        if user_input in ["hi", "hello", "hey"]:
            response = "Hello! 👋 I am your simple chatbot."

        elif "help" in user_input:
            response = "I can greet you, tell time, and explain my features."

        elif "time" in user_input:
            current_time = datetime.now().strftime("%H:%M:%S")
            response = f"⏰ Current time is {current_time}"

        elif "what can you do" in user_input:
            response = "I can respond to greetings, provide time, and handle simple queries."

        elif user_input in ["bye", "exit"]:
            response = "Goodbye! 👋"

        else:
            response = "Sorry, I didn’t understand. Try 'help'."

        print(f"User said: {user_input}")
        print(f"Bot response: {response}")

        try:
            await turn_context.send_activity(MessageFactory.text(response))
        except Exception as e:
            print(f"Reply send skipped during curl test: {e}")