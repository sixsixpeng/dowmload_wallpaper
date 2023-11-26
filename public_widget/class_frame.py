# -*- coding: UTF-8 -*-
# 2023/11/26 23:24
from PIL import Image
from PIL.ImageTk import PhotoImage as pil_PhotoImage
from ttkbootstrap.scrolled import ScrolledFrame
from ttkbootstrap import Button
from tools.get_configer import my_configer
from tools.get_logger import my_loger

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
        self.autohide_scrollbar()

        self.add_img_class()

    def add_img_class(self):
        """
        以按钮图片形式添加图片到ScrolledFrame中
        :param img: 带图片信息的列表,建议格式为如下示,其中name为包含完整地址不带.jpg的地址
            {name:xxx,
            img_url:{
                size1:url,
                size2:url,
                ...}
                }
        :return:
        """
        row = 0
        for column in range(len(self.img_class_list)):
            class_info = self.img_class_list[column]

            button_image = Image.open(f"../cache/{self.cover_type}_cover/{self.img_class_list[column][0]}.jpg")
            button_image.thumbnail(size=(256, 192))
            button_image = pil_PhotoImage(button_image)

            btn = Button(self, text=f"{class_info[1]}", image=button_image, compound='bottom')

            self.class_btn_list.append(btn)

            btn.image = button_image
            setattr(btn, "class_id", class_info[0])
            setattr(btn, "class_name", class_info[1])

            if column % self.line_num == 0 and column != 0:
                row += 1

            btn.grid(row=row, column=column % self.line_num, ipadx=10, ipady=30)
            self.master.grid_rowconfigure(row, weight=1)
            self.master.grid_columnconfigure(column % self.line_num, weight=1)
