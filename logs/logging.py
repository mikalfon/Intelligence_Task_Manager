import logging

logger = logging.basicConfig(
     filename='logs.file.log',
     level=logging.INFO, 
     format= '%(asctime)s | %(levelname)s | %(message)s',
    )

logger  = logging.getLogger()

logger.info("hello")