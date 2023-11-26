# -*- coding: UTF-8 -*-
# 2023/11/26 23:30
import requests
from tools.get_configer import my_configer
from tools.get_logger import my_loger

configer = my_configer()
logger = my_loger()


class multi_threaded_download:
    """
    在线程池进行独立下载
    """

    def __init__(self, download_img_list):
        self.download_img_list = download_img_list

    def run(self):
        for img_info in self.download_img_list:
            url = img_info[0]
            save_path = img_info[1]

    def download_img(self, url: str, save_path: str) -> None:
        """
        根据传入的图片地址,进行下载
        :param url: 图片url
        :param save_path: 保存路径
        """
        save_path = f"{save_path}.jpg"
        r = requests.get(url)
        response = r.content

        with open(save_path, "wb") as f:
            f.write(response)

        r.close()

        logger.info(f"地址:{url}---{save_path}保存成功")
