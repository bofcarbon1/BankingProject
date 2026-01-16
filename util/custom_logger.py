import logging
from functools import lru_cache
from pydantic import BaseModel

DATE_FORMAT = "%d %b %Y | %H:%M:%S"
LOGGER_FORMAT = "%(asctime)s | %(message)s"


class LoggerConfig(BaseModel):
    handlers: list
    format: str
    date_format: str | None = None
    logging.basicConfig(filename='example.log', encoding='utf-8', level=logging.DEBUG)
    level: int = logging.INFO

    @lru_cache
    def get_logger_config(self):
        """Installs RichHandler (Rich library) if not in production
        environment, or use the production log configuration.
        """

        from rich.logging import RichHandler

        handler_format = logging.Formatter(
            LOGGER_FORMAT, datefmt=DATE_FORMAT)

        return LoggerConfig(
            handlers=[
                RichHandler(
                    rich_tracebacks=True,
                    tracebacks_show_locals=True,
                    show_time=False
                ),
            ],
            format=None,
            date_format=DATE_FORMAT,
        )

    def setup_rich_logger(self):
        """Cycles through uvicorn root loggers to
        remove handler, then runs `get_logger_config()`
        to populate the `LoggerConfig` class with Rich
        logger parameters.
        """

        # Remove all handlers from root logger
        # and propagate to root logger.
        for name in logging.root.manager.loggerDict.keys():
            logging.getLogger(name).handlers = []
            logging.getLogger(name).propagate = True

        logger_config = self.get_logger_config()  # get Rich logging config

        logging.basicConfig(
            level=logger_config.level,
            format=logger_config.format,
            datefmt=logger_config.date_format,
            handlers=logger_config.handlers,
        )
