import logging
from .kafka_consumer import get_kafka_consumer
from .message_processor import MessageProcessor

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("worker")

def main():
    log.info("Starting worker...")
    processor = MessageProcessor()
    consumer = get_kafka_consumer("user_requests", "logic-worker")

    for message in consumer:
        processor.handle_message(message.value)

if __name__ == "__main__":
    main()
