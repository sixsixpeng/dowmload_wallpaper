# -*- coding: UTF-8 -*-
# 2023/11/19 17:34
from os.path import isfile
import sys
import time
from loguru import logger
import requests
import configparser
import os
import threading


class other_tool:
    @staticmethod
    def get_logger() -> logger:
        """
        返回日志器
        设置log,返回loger直接调用即可
        logger.trace("'trace'级别日志,严重度值5")
        logger.debug("'debug'级别日志,严重度值10")
        logger.info("'info'级别日志,严重度值20")
        logger.success("'success'级别日志,严重度值25")
        logger.warning("'warning'级别日志,严重度值30")
        logger.error("'error'级别日志,严重度值40")
        logger.critical("'critical'级别日志,严重度值50")
        """
        log_format = "<level> {time:YYYY-MM-DD HH:mm:ss.ms} | {level} | ThreadID-{thread} | {module}.{function}:{line} | {message} </level>"
        logger.remove()  # 先删除默认样式
        logger.add(sys.stdout, level=10, format=log_format, colorize=True)  # 输出到控制台,并设置输出最低为5，自定义日志颜色

        # 每天创建log文件,并设置最低输出为5
        current_timestamp = time.time()
        format_time = time.localtime(current_timestamp)
        # file_name = f"./log/{time.strftime('%Y%m%d', format_time)}.log"
        logger.add("./log/run.log", rotation='00:00', level=5)
        return logger

    @staticmethod
    def get_configparser():
        """
        返回配置文件记录器
        """
        configer = configparser.ConfigParser()

        if isfile("./config.ini"):
            configer.read('./config.ini')
        else:
            configer.add_section("main")
            configer.set("main", "style", "cyborg")

            with open('config.ini', 'w') as w_ini:  # 将修改后的配置数据写回到文件中
                configer.write(w_ini)
        return configer


class multi_threaded_download:
    """
    在线程池进行独立下载
    """

    def __init__(self):
        pass

    def run(self):
        pass

    @staticmethod
    def download_img(url: str, save_path: str = os.getcwd()) -> None:
        """
        根据传入的图片地址,进行下载
        :param url: 图片url
        :param save_path: 保存路径
        """
        pass


class computer_tool:

    @staticmethod
    def get_class() -> list:
        """
        请求并处理后返回手机图片对应分类
        竖屏：
            分类：http://service.picasso.adesk.com/v1/vertical/category?limit=30&skip=30&adult=false&first=1&order=hot
            分类下图片列表：http://service.picasso.adesk.com/v1/vertical/category/{上面分类ID4e4d610cdf714d}/vertical?limit={每页数量}&skip={跳过数量，0起}&adult=false&first=1&url=http://service.picasso.adesk.com/v1/vertical/category/4e4d610cdf714d2966000003/vertical&order=new
            图片地址：   img 1080*1920      preview最大尺寸

            最新：http://service.picasso.adesk.com/v1/vertical/vertical?limit={每页数量,默认16}&skip={跳过数量}&adult=false&first=1&url=http://service.picasso.adesk.com/v1/vertical/vertical&order=new
            搜索：http://so.picasso.adesk.com/v1/search/vertical/resource/{搜索关键词}?limit={每页数量,默认16}&channel=default&skip={跳过数量}&adult=false&first=0&order=new
        """
        pass

    @staticmethod
    def get_page_img(class_id: str, pageNo: int, page_sum):
        """
        根据类别id和页码获取对应分页所有图片地址
        :param class_id: 分类id
        :param pageNo: 页码
        :param page_sum: 单页图片数
        :return: 返回图片信息
        """
        pass

    @staticmethod
    def get_new(*arg, **kwargs) -> list:
        """
        获取最新列表,参数待定
        :param arg:
        :param kwargs:
        :return:
        """
        pass

    @staticmethod
    def get_search(*arg, **kwargs) -> list:
        """
        根据搜索词获取搜索结果
        :param arg:
        :param kwargs:
        :return:
        """
        pass


class phone_tool:
    @staticmethod
    def computer_get_class() -> list:
        """
        请求并处理后返回电脑图片对应分类
        横屏：
        分类：http://wallpaper.apc.360.cn/index.php?c=WallPaper&a=getAllCategoriesV2&from=360chrome&adult=false&first=1&order=hot
        分类下地址分页获取：http://wallpaper.apc.360.cn/index.php?c=WallPaper&a=getAppsByCategory&cid={取上面分类id}&start={从0起累加壁纸数}&count={获取的本页壁纸总数，默认16}&from=360chrome
        壁纸地址：取上面返回地址data信息中的几个不同img尺寸，其中url是最大的4K
        """
        pass

    @staticmethod
    def get_page_img(class_id: str, pageNo: int, page_sum):
        """
        根据类别id和页码获取对应分页所有图片地址
        :param class_id: 分类id
        :param pageNo: 页码
        :param page_sum: 单页图片数
        :return: 返回图片信息
        """
        pass


if __name__ == '__main__':
    pass
