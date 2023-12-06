# -*- coding: UTF-8 -*-
# 2023/11/26 23:30
import os.path
from concurrent.futures import ThreadPoolExecutor
from tkinter import Button

import _tkinter
import requests
from retry import retry

from tools.get_configer import my_configer
from tools.get_logger import get_logger
from tools.img_tool import set_pil_img
from tools.show_toast import show_toast

configer = my_configer()
loger = get_logger()


class pool_download_cover:
    """
    在线程池进行独立下载分类封面,并after回调更新封面
    传入的btn_list 确保btn包含以下属性
        getattr(btn, "btn_img_id")
        getattr(btn, "btn_img_url")
        getattr(btn, "btn_name")
        getattr(btn, "btn_cover_save_path")
    """

    def __init__(self, button_list: list):
        """
        批量下载任务
        :param button_list: 待下载图片列表
        """
        self.button_list = button_list  # btn可获取信息:btn_img_id/btn_img_url/btn_img_save_path

        self.run()

    def run(self):
        with ThreadPoolExecutor(max_workers=8) as download_pool:  # 创建一个最大容纳数量为max_workers的线程池
            for class_button in self.button_list:
                btn_cover_save_path = getattr(class_button, "btn_cover_save_path")

                if not os.path.isfile(btn_cover_save_path):
                    url = getattr(class_button, "btn_img_url")

                    task_future = download_pool.submit(self.download_img, url, btn_cover_save_path)

                    setattr(task_future, "class_button", class_button)

                    loger.info(f"提交下载[{getattr(class_button, 'btn_name')}]分类按钮封面任务, id:{getattr(class_button, 'btn_img_id')}, 保存位置:{getattr(class_button, 'btn_cover_save_path')}, 图片url:{getattr(class_button, 'btn_img_url')}")

                    # 给所有task_future添加完成回调任务
                    task_future.add_done_callback(self.future_call_back)

                else:
                    loger.info(f"已下载封面,直接更新[{getattr(class_button, 'btn_name')}]分类按钮封面, id:{getattr(class_button, 'btn_img_id')}, 保存位置:{getattr(class_button, 'btn_cover_save_path')}, 图片url:{getattr(class_button, 'btn_img_url')}")
                    class_button.after_idle(self.update_btn_img, class_button)

            download_pool.shutdown()

    def future_call_back(self, task_future):
        class_button: Button = getattr(task_future, "class_button")

        try:
            task_future_result = task_future.result()

            # 如果返回None表示下载成功,更新对应按钮图片
            if task_future_result is None:
                class_button.after_idle(self.update_btn_img, class_button)
                loger.info(f"线程回调更新[{getattr(class_button, 'btn_name')}]分类按钮封面, id:{getattr(class_button, 'btn_img_id')}, 保存位置:{getattr(class_button, 'btn_cover_save_path')}, 图片url:{getattr(class_button, 'btn_img_url')}")
        except:
            task_future_exception = task_future.exception()
            loger.error(f"经过多次尝试,仍有future下载错误,报错信息为:{type(task_future_exception)}分类:{getattr(class_button, 'btn_name')}, id:{getattr(class_button, 'btn_img_id')}, save_path:{getattr(class_button, 'btn_cover_save_path')}")

            message = f"经过多次尝试,仍有future下载错误,报错信息为:{type(task_future_exception)}分类:{getattr(class_button, 'btn_name')}, id:{getattr(class_button, 'btn_img_id')}, save_path:{getattr(class_button, 'btn_cover_save_path')}"
            class_button.after_idle(show_toast, message)

    def update_btn_img(self, class_button):
        try:
            button_img_save_path = getattr(class_button, "btn_cover_save_path")

            button_pil_image = set_pil_img(button_img_save_path, size=(256, 192))  # 此处由于只给分类用所以固定，根据需要可调整

            class_button.config(image=button_pil_image, compound='bottom')
            class_button.image = button_pil_image
            class_button.update()

        except _tkinter.TclError:
            loger.warning(f"已下载多选按钮封面,直接更新过程中遇到错误,可能所在窗口已关闭忽略!! save_path:{save_path}, img_url:{url}")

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
