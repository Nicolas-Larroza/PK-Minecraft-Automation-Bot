import logging, minescript

logger = logging.getLogger("SimpleLogger")
logger.setLevel(logging.DEBUG)

file_handler = logging.FileHandler("app.log")
logger.addHandler(file_handler)

def info_log(message):
    logger.info(message)
    minescript.echo(message)
