# -*- coding: UTF-8 -*-
# 2023/11/26 23:26
import sys
from loguru import logger


class my_loger:
    def __init__(self):
        self.get_logger()

    def get_logger(self) -> logger:
        """
        返回日志器
        设置log,返回loger直接调用即可
        """
        self.loger = logger
        log_format = "<level> {time:YYYY-MM-DD HH:mm:ss.ms} | {level} | ThreadID-{thread} | {module}.{function}:{line} | {message} </level>"
        self.loger.remove()  # 先删除默认样式

        # 输出到控制台,并设置输出最低为5，自定义日志颜色
        self.loger.add(sys.stdout, level=5, format=log_format, colorize=True)

        # 每天创建log文件,并设置最低输出为5
        self.loger.add("./log/run.log", rotation='00:00', level=5)

    def trace(self, __message: str, *args, **kwargs):
        """
        'trace'级别日志,严重度值5
        """
        self.loger.trace(__message, *args, **kwargs)

    def debug(self, __message: str, *args, **kwargs):
        """
        'debug'级别日志,严重度值10"
        """
        self.loger.debug(__message, *args, **kwargs)

    def info(self, __message: str, *args, **kwargs):
        """
        'info'级别日志,严重度值20
        """
        self.loger.info(__message, *args, **kwargs)

    def success(self, __message: str, *args, **kwargs):
        """
        'success'级别日志,严重度值25
        """
        self.loger.success(__message, *args, **kwargs)

    def warning(self, __message: str, *args, **kwargs):
        """
        'warning'级别日志,严重度值30
        """
        self.loger.warning(__message, *args, **kwargs)

    def error(self, __message: str, *args, **kwargs):
        """
        'error'级别日志,严重度值40
        """
        self.loger.error(__message, *args, **kwargs)

    def critical(self, __message: str, *args, **kwargs):
        """
        'critical'级别日志,严重度值50
        """
        self.loger.critical(__message, *args, **kwargs)


if __name__ == '__main__':
    loger = my_loger()
    loger.info("123123")
