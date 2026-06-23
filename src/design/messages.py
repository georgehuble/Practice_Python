import enum
from dataclasses import dataclass


class MessageType(enum.Enum):
    TELEGRAM = enum.auto()
    MATTERMOST = enum.auto()
    SLACK = enum.auto()


@dataclass
class JsonMessage:
    message_type: MessageType
    payload: dict


class Distributor:
    """Этот класс должен выступать в роли распределительного пункта,
    который определяет, в какой тип парсера направялть входящее сообщение"""

    def get_parser(self, message_type):
        if message_type == MessageType.TELEGRAM:
            return TelegramParser()
        elif message_type == MessageType.SLACK:
            return SlackParser()
        return MattermostParser()


class Parser:
    """Базовый класс парсер"""
    pass


class ParsedMessage:
    """There is no need to describe anything here."""


class TelegramParser(Parser):
    def parse(self, message: JsonMessage) -> ParsedMessage:
        # Здесь логика парсинга Telegram
        return ParsedMessage()


class SlackParser(Parser):
    def parse(self, message: JsonMessage) -> ParsedMessage:
        # Здесь логика парсинга Slack
        return ParsedMessage()


class MattermostParser(Parser):
    def parse(self, message: JsonMessage) -> ParsedMessage:
        # Здесь логика парсинга Mattermost
        return ParsedMessage()
