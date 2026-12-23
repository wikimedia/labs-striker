import json
import logging
import warnings

from striker.logging import CeeFormatter


def test_cee_formatter_writes_utc_timestamp_without_warnings():
    record = logging.LogRecord(
        "striker", logging.WARNING, __file__, 1, "hello", None, None
    )
    record.created = 1766485500.123456
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        line = CeeFormatter(message_type="striker", fqdn=False).format(record)
    assert line.startswith("@cee: ")
    event = json.loads(line.removeprefix("@cee: "))
    assert event["@timestamp"] == "2025-12-23T10:25:00.123Z"
