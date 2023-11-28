# -*- coding: UTF-8 -*-
# 2023/11/26 23:24
from PIL import Image
from PIL.ImageTk import PhotoImage as pil_PhotoImage
from ttkbootstrap.scrolled import ScrolledFrame
from ttkbootstrap import Button
from tools.get_configer import my_configer
from tools.get_logger import my_loger
from tools.pool_download import thread_pool_download
from tools.img_tool import set_pil_img

configer = my_configer()
logger = my_loger()


class img_class_frame(ScrolledFrame):
    def __init__(self, cover_type: str, line_num, img_class_list, **kwargs):
        super().__init__(**kwargs)

        self.master = kwargs["master"]
        self.line_num = line_num
        self.img_class_list = img_class_list
        self.cover_type = cover_type
        self.class_btn_list = list()  # 生成的所有按钮
        self.download_img_list = list()  # 待下载的图片列表，按照右边方式传递[[url, save_path],[url, save_path]...]
        self.autohide_scrollbar()

        self.asynchronous_update = self.add_img_class()

    def add_img_class(self):
        """
        以按钮图片形式添加图片到ScrolledFrame中
        :param img: 带图片信息的列表
        :return:
        """
        row = 0
        for column in range(len(self.img_class_list)):
            class_info = self.img_class_list[column]

            # 创建组件并给组件添加img_id、img_url、save_path属性方便后面异步使用
            btn = Button(self, text=f"{class_info[1]}")
            btn_img_id = class_info[0]
            btn_img_url = class_info[1]
            btn_img_save_path = f"./cache/{self.cover_type}/{class_info[0]}.jpg"
            setattr(btn, "img_id", btn_img_id)
            setattr(btn, "img_url", btn_img_url)
            setattr(btn, "img_save_path", btn_img_save_path)

            self.class_btn_list.append(btn)
            self.download_img_list.append([btn_img_url, btn_img_save_path])

            setattr(btn, "class_id", class_info[0])
            setattr(btn, "class_name", class_info[1])

            if column % self.line_num == 0 and column != 0:
                row += 1

            btn.grid(row=row, column=column % self.line_num, ipadx=10, ipady=30)
            self.master.grid_rowconfigure(row, weight=1)
            self.master.grid_columnconfigure(column % self.line_num, weight=1)

            # 异步去缓存封面
            thread_pool_download(, self.asynchronous_update)

            yield
            for button in self.class_btn_list:
                button_img_id = getattr(button, "img_id")
                button_img_url = getattr(button, "img_url")
                button_img_save_path = getattr(button, "img_save_path")

                button_pil_image = set_pil_img(button_img_save_path, size=(256, 192))  # 此处由于只给分类用所以固定，根据需要可调整

                button.config(image=button_pil_image, compound='bottom')
                button.image = button_pil_image
