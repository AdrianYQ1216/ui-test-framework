import logging.config
import os
import yaml

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.path.join(BASE_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)

LOG_CFG_PATH = os.path.join(BASE_DIR, "config", "logging.yaml")

if os.path.exists(LOG_CFG_PATH):
    with open(LOG_CFG_PATH, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

        if "handlers" in cfg and "file" in cfg["handlers"]:
            cfg["handlers"]["file"]["filename"] = os.path.join(LOG_DIR, "system.log")

        logging.config.dictConfig(cfg)
else:
    # fallback
    logger = logging.getLogger("root")
    logger.setLevel(logging.ERROR)

    # 控制台 Handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.ERROR)
    console_formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(threadName)s | %(name)s | %(message)s"
    )
    console_handler.setFormatter(console_formatter)
    logger.addHandler(console_handler)

    # 文件 Handler
    file_handler = logging.FileHandler(os.path.join(LOG_DIR, "system.log"), mode="a", encoding="utf-8")
    file_handler.setLevel(logging.ERROR)
    file_formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(threadName)s | %(name)s | %(message)s"
    )
    file_handler.setFormatter(file_formatter)
    logger.addHandler(file_handler)

# 获取 logger
logger = logging.getLogger("root")

