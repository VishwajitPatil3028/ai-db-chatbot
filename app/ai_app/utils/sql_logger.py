import logging

logging.basicConfig(
    filename="sql_queries.log",
    level=logging.INFO,
    format="%(asctime)s %(message)s",
)

logger = logging.getLogger(__name__)