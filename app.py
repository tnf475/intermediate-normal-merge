import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def add(a, b):
    logger.info(f"Adding {a} + {b}")
    return a + b

def subtract(a, b):
    logger.info(f"Subtracting {a} - {b}")
    return a - b

if __name__ == "__main__":
    result = add(5, 3)
    logger.info(f"Result: {result}")
    print(f"Result: {result}")
