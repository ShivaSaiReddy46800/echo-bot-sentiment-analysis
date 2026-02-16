# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License.

from botbuilder.core import ActivityHandler, MessageFactory, TurnContext
from botbuilder.schema import ChannelAccount
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential
from config import DefaultConfig
CONFIG = DefaultConfig()

text_analytics_client = TextAnalyticsClient(
    endpoint=CONFIG.ENDPOINT_URI,
    credential=AzureKeyCredential(CONFIG.API_KEY)
)


class EchoBot(ActivityHandler):

    async def on_message_activity(self, turn_context: TurnContext):
        user_message = turn_context.activity.text

        documents = [user_message]

        response = text_analytics_client.analyze_sentiment(documents=documents)

        for doc in response:
            sentiment = doc.sentiment

        await turn_context.send_activity(f"Sentiment: {sentiment}")
        
