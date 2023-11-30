# -*- coding: UTF-8 -*-
# 2023/11/29 21:17

import os.path
from concurrent.futures import ThreadPoolExecutor, wait
import requests
from retry import retry
from tools.img_tool import set_pil_img
from tkinter import messagebox, Button

from tools.get_configer import my_configer
from tools.get_logger import my_loger

configer = my_configer()
loger = my_loger()


class pool_download_preview:
    """
    在线程池进行独立下载分类封面,并after回调更新封面
    """

    def __init__(self, url_save_path_list: list):
        """
        批量下载任务
        :param download_list: 待下载图片列表[[img_url, save_path]]...
        """
        self.url_save_path_list = url_save_path_list

        self.run()

    def run(self):
        with ThreadPoolExecutor(max_workers=8) as download_pool:  # 创建一个最大容纳数量为max_workers的线程池
            for url_save_path in self.url_save_path_list:
                url = url_save_path[0]
                save_path = url_save_path[1]

                download_future = download_pool.submit(self.download_img, url, save_path)

                setattr(download_future, "url", url)
                setattr(download_future, "save_path", save_path)

                loger.info(f"提交下载任务, 保存位置:{save_path}, 图片url:{url}")

                # 给所有task_future添加完成回调任务
                download_future.add_done_callback(self.future_call_back)

            download_pool.shutdown()

    def future_call_back(self, task_future):
        url = getattr(task_future, "url")
        save_path = getattr(task_future, "save_path")
        try:
            # 如果返回None表示下载成功,更新对应按钮图片
            if task_future is None:
                loger.info(f"下载完成线程回调更新, 保存位置:{save_path}, 图片url:{url}")
        except:
            task_future_exception = task_future.exception()
            loger.error(f"经过多次尝试,仍下载错误,报错信息为:{type(task_future_exception)}-保存位置:{save_path}, 图片url:{url}")

    @retry(tries=5)
    def download_img(self, url: str, save_path: str) -> None:
        """
        根据传入的图片地址,进行下载
        :param self:
        :param url: 图片url
        :param save_path: 保存路径
        :return:
        """

        r = requests.get(url)
        response = r.content

        with open(save_path, "wb") as f:
            f.write(response)

        r.close()

        loger.info(f"图片保存成功,保存位置:{save_path},图片url:{url}")


if __name__ == '__main__':
    pass
