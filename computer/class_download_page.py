# -*- coding: UTF-8 -*-
# 2023/11/26 23:38
import os
from ttkbootstrap import Toplevel, Button, Frame, Label
from tools.img_tool import set_pil_img
from computer.download_page_frame import download_page_frame
from tools.get_configer import my_configer
from tools.get_logger import get_logger

configer = my_configer()
loger = get_logger()


class class_download_page(Toplevel):
    """
    电脑壁纸
    """

    def __init__(self, class_id_cover_url_name_save_path_list, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.class_id_cover_url_name_save_path_list = class_id_cover_url_name_save_path_list

        self.windows_init()
        self.setupUI()
        self.setlayout()
        self.setCallback()
        self.setBalloon()

    def windows_init(self):
        """
        窗口初始化配置
        """
        self.place_window_center()  # 窗口居中
        self.minsize(910, 800)
        self.grab_set()  # 设置为模态窗口

    def setupUI(self):
        """
        创建组件
        """
        self.computer_frame = Frame(self)
        self.btn_frame = Frame(self.computer_frame)
        # 下载分类布局
        self.download_page_frame = download_page_frame(self.class_id_cover_url_name_save_path_list, line_num=3, master=self.computer_frame)

        # 确认下载按钮
        self.confirm_download_button_img = set_pil_img("./img/confirm.png", (50, 50))
        self.confirm_download_button = Button(self.btn_frame, text="确认下载", image=self.confirm_download_button_img, compound='bottom')

        # 保存按钮,保存label
        self.save_path = os.path.abspath('./')
        self.save_to_button_img = set_pil_img("./img/set_save_path.png", (50, 50))
        self.save_to_button = Button(self.btn_frame, text="保存至", image=self.save_to_button_img, compound='bottom')
        self.save_to_label = Label(self.btn_frame, text=self.save_path)

        loger.info(f"电脑壁纸窗口组件创建")

    def setlayout(self):
        """
        组件布局
        """
        self.computer_frame.place(relx=0, rely=0, relwidth=1, relheight=1)

        self.btn_frame.place(relx=0, rely=0, relwidth=1, relheight=0.11)
        self.download_page_frame.place(relx=0, rely=0.12, relwidth=1, relheight=0.88)

        self.confirm_download_button.pack(side="left", padx=10)
        self.save_to_button.pack(side="left", padx=10)
        self.save_to_label.pack(side="left", padx=10)

        self.update()

        loger.info(f"电脑壁纸窗口组件布局")

    def setCallback(self):
        """
        设置组件回调方法
        """
        self.confirm_download_button.config(command=lambda: self.download_page_frame.get_select_btn())

    def setBalloon(self):
        """
        设置组件提示气泡
        """
        pass

        loger.info(f"电脑壁纸窗口组件设置提示")
