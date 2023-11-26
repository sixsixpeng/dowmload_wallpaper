# -*- coding: UTF-8 -*-
# 2023/11/26 23:26
import sys

from loguru import logger


class my_loger():
    def __init__(self):
        self.loger = self.get_logger()

    def get_logger(self) -> logger:
        """
        返回日志器
        设置log,返回loger直接调用即可
        """
        log_format = "<level> {time:YYYY-MM-DD HH:mm:ss.ms} | {level} | ThreadID-{thread} | {module}.{function}:{line} | {message} </level>"
        logger.remove()  # 先删除默认样式
        logger.add(sys.stdout, level=10, format=log_format, colorize=True)  # 输出到控制台,并设置输出最低为5，自定义日志颜色

        # 每天创建log文件,并设置最低输出为5
        logger.add("../log/run.log", rotation='00:00', level=5)
        return logger

    def trace(self, *args, **kwargs):
        """
        'trace'级别日志,严重度值5
        """
        self.loger.trace(*args, **kwargs)

    def debug(self, *args, **kwargs):
        """
        'debug'级别日志,严重度值10"
        """
        self.loger.trace(*args, **kwargs)

    def info(self, *args, **kwargs):
        """
        'info'级别日志,严重度值20
        """
        self.loger.trace(*args, **kwargs)

    def success(self, *args, **kwargs):
        """
        'success'级别日志,严重度值25
        """
        self.loger.trace(*args, **kwargs)

    def warning(self, *args, **kwargs):
        """
        'warning'级别日志,严重度值30
        """
        self.loger.trace(*args, **kwargs)

    def error(self, *args, **kwargs):
        """
        'error'级别日志,严重度值40
        """
        self.loger.trace(*args, **kwargs)

    def critical(self, *args, **kwargs):
        """
        'critical'级别日志,严重度值50
        """
        self.loger.trace(*args, **kwargs)
