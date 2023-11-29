# -*- coding: UTF-8 -*-
# 2023/11/26 23:24
import os.path

from PIL import Image
from PIL.ImageTk import PhotoImage as pil_PhotoImage
from threading import Thread
from ttkbootstrap.scrolled import ScrolledFrame
from ttkbootstrap import Button
from tools.pool_download_cover import thread_pool_download_cover
from tools.img_tool import set_pil_img
from tools.get_configer import my_configer
from tools.get_logger import my_loger

configer = my_configer().configer
loger = my_loger().loger


class img_class_frame(ScrolledFrame):
    def __init__(self, cover_type: str, line_num, class_id_cover_url_name_save_path_list, **kwargs):
        super().__init__(**kwargs)

        self.master = kwargs["master"]
        self.line_num = line_num
        self.class_id_cover_url_name_save_path_list = class_id_cover_url_name_save_path_list
        self.cover_type = cover_type
        self.class_btn_list = list()  # 生成的所有按钮
        self.autohide_scrollbar()

        self.add_img_class()

    def add_img_class(self):
        """
        以按钮图片形式添加图片到ScrolledFrame中
        :param img: 带图片信息的列表
        :return:
        """
        row = 0
        for column in range(len(self.class_id_cover_url_name_save_path_list)):
            class_id_cover_url_name_save_path = self.class_id_cover_url_name_save_path_list[column]

            # 创建组件并给组件添加img_id、img_url、save_path属性方便后面异步使用
            btn = Button(self, text=f"{class_id_cover_url_name_save_path[2]}")

            # 绑定属性方便线程池调用
            setattr(btn, "btn_img_id", class_id_cover_url_name_save_path[0])
            setattr(btn, "btn_img_url", class_id_cover_url_name_save_path[1])
            setattr(btn, "btn_name", class_id_cover_url_name_save_path[2])
            setattr(btn, "btn_cover_save_path", os.path.abspath(class_id_cover_url_name_save_path[3]))

            self.class_btn_list.append(btn)

            if column % self.line_num == 0 and column != 0:
                row += 1

            btn.grid(row=row, column=column % self.line_num, ipadx=10, ipady=30)
            self.master.grid_rowconfigure(row, weight=1)
            self.master.grid_columnconfigure(column % self.line_num, weight=1)

            loger.info(f"批量生成[{class_id_cover_url_name_save_path[0]},{class_id_cover_url_name_save_path[2]}]按钮!")

        thread_pool_download_thred = Thread(target=thread_pool_download_cover, args=(self.class_btn_list,), daemon=True)
        thread_pool_download_thred.start()
