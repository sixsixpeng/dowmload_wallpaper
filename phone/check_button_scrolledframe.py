# -*- coding: UTF-8 -*-
# 2023/11/30 20:49
import os.path
from threading import Thread

import requests
from ttkbootstrap.scrolled import ScrolledFrame
from ttkbootstrap import Checkbutton, BooleanVar
from phone.double_clicked_top import double_clicked_top
from tools.get_configer import my_configer
from tools.get_logger import get_logger
from phone.pool_download_preview_img import pool_download_phone_preview_img

configer = my_configer()
loger = get_logger()


class check_button_scrolledframe(ScrolledFrame):
    def __init__(self, line_num, img_url_save_path_list, **kwargs):
        """
        [
            {"img_name": f'{"_".join(img_info["tag"])}_{img_info["id"]}.jpg',
             "img_id": img_info["id"],
             "img_tag": ...,
             "img_url":
                 {
                     "thumb": img_info["thumb"],  # 预览350*540
                     "img": img_info["img"],  # 标准大小1080*1920
                     "preview": img_info["preview"]  # 最大2000*300,存在损坏的
                 }
             } for img_info in response["res"]["vertical"]
        ]

        btn_img_id = getattr(btn, "btn_img_id")
        btn_img_url = getattr(btn, "btn_img_url")
        btn_name = getattr(btn, "btn_name")
        btn_cover_save_path = getattr(btn, "btn_cover_save_path")
        """
        super().__init__(**kwargs)

        self.master = kwargs["master"]
        self.line_num = line_num
        self.img_tag_id_urls_list = img_url_save_path_list

        self.class_page_btn_list = list()  # 生成的所有按钮
        self.autohide_scrollbar()

        self.add_img_class()

    def add_img_class(self):
        """
        以按钮图片形式添加图片到ScrolledFrame中
        """
        row = 0
        for column in range(len(self.img_tag_id_urls_list)):
            img_name_id_urls = self.img_tag_id_urls_list[column]

            # 创建组件并给组件添加img_id、img_url、save_path属性方便后面异步使用
            btn_variable = BooleanVar()
            check_btn = Checkbutton(self, variable=btn_variable)

            # 绑定属性方便线程池调用
            setattr(check_btn, "variable", btn_variable)
            setattr(check_btn, "img_name_id_urls", img_name_id_urls)

            # 设置双击预览
            check_btn.bind("<Double-Button-1>", self.double_clicked)

            # 布局和拉伸策略
            if column % self.line_num == 0 and column != 0:
                row += 1
            check_btn.grid(row=row, column=column % self.line_num, ipadx=10, ipady=10)
            self.master.grid_rowconfigure(row, weight=1)
            self.master.grid_columnconfigure(column % self.line_num, weight=1)

            loger.info(f"批量生成多选按钮预览,按钮绑定信息:{img_name_id_urls}")

            # 把生成的按钮加入按钮列表
            self.class_page_btn_list.append(check_btn)

        thread_pool_download_thred = Thread(target=pool_download_phone_preview_img, args=(self.class_page_btn_list,), daemon=True)
        thread_pool_download_thred.start()

    def get_select_btn(self):
        """
        获取当前所有已勾选的按钮列表
        """
        class_page_select_btn_list = list()
        for check_button in self.class_page_btn_list:
            button_select_state = getattr(check_button, "variable").get()
            if button_select_state:
                class_page_select_btn_list.append(check_button)

        return class_page_select_btn_list

    def double_clicked(self, event):
        """
        预览按钮双击回调
        """
        button = event.widget
        img_url = getattr(button, "img_name_id_urls")["img_urls"]["img"]
        img_name = getattr(button, "img_name_id_urls")["img_name"]
        img_tag = getattr(button, "img_name_id_urls")["img_tag"]

        save_path = os.path.abspath(f"./cache/phone_cache/max_{img_name}")

        self.download_img(img_url, save_path)

        double_clicked_top(save_path,
                           title=img_tag,  # 窗口标题
                           resizable=(False, False)  # 拉伸策略
                           )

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

        loger.info(f"预览图片保存成功,保存位置:{save_path},图片url:{url}")
