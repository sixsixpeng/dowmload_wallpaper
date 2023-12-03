# -*- coding: UTF-8 -*-
# 2023/11/29 20:35
import os
from ttkbootstrap import Toplevel, Button, Frame, Label, IntVar
from ttkbootstrap.tooltip import ToolTip
from tkinter import filedialog
from tools.img_tool import set_pil_img
from phone.download_page_frame import download_page_frame
from tools.get_configer import my_configer
from tools.get_logger import get_logger
from tools.input_validation import int_placeholder_Entry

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
        self.minsize(910, 800)
        self.grab_set()  # 设置为模态窗口
        self.place_window_center()  # 窗口居中

    def setupUI(self):
        """
        创建组件
        """
        self.phone_frame = Frame(self)
        self.btn_frame = Frame(self.phone_frame)
        # 下载分类布局
        self.download_page_frame = download_page_frame(self.class_id_cover_url_name_save_path_list, line_num=3, master=self.phone_frame)

        # 确认下载按钮
        self.confirm_download_button_img = set_pil_img("./img/confirm.png", (50, 50))
        self.confirm_download_button = Button(self.btn_frame, text="确认下载", image=self.confirm_download_button_img, compound='bottom')

        # 下载数量
        self.number_of_downloads = IntVar(self, 100)
        self.number_of_downloads_entry = int_placeholder_Entry(self.btn_frame, placeholder="在此填写选择分类下载数量", textvariable=self.number_of_downloads)

        # 保存按钮,保存label
        self.save_path = os.path.abspath('./')
        self.save_to_button_img = set_pil_img("./img/set_save_path.png", (50, 50))
        self.save_to_button = Button(self.btn_frame, text="保存至", image=self.save_to_button_img, compound='bottom')
        self.save_to_label = Label(self.btn_frame, text=self.save_path)

        # 全选
        self.select_all_btn_img = set_pil_img("./img/select_all.png", (50, 50))
        self.select_all_btn = Button(self.btn_frame, text="下载所有分类", image=self.select_all_btn_img, compound='bottom')

        loger.info(f"电脑壁纸窗口组件创建")

    def setlayout(self):
        """
        组件布局
        """
        self.phone_frame.place(relx=0, rely=0, relwidth=1, relheight=1)

        self.btn_frame.place(relx=0, rely=0, relwidth=1, relheight=0.11)
        self.download_page_frame.place(relx=0, rely=0.12, relwidth=1, relheight=0.88)

        self.confirm_download_button.pack(side="left", padx=10)
        self.select_all_btn.pack(side="left", padx=10)
        self.number_of_downloads_entry.pack(side="left", padx=10)
        self.save_to_button.pack(side="left", padx=10)
        self.save_to_label.pack(side="left", padx=10)

        self.update()

        loger.info(f"电脑壁纸窗口组件布局")

    def setCallback(self):
        """
        设置组件回调方法
        """
        self.save_to_button.config(command=self.get_save_to_path)
        self.confirm_download_button.config(command=self.confirm_download_button_callback)
        self.select_all_btn.config(command=self.select_all_callback)

    def setBalloon(self):
        """
        设置组件提示气泡
        """
        ToolTip(self.confirm_download_button, "点击此处提交下载,会根据选择分类、设置数量、保存位置进行自动下载")
        ToolTip(self.save_to_button, "点击更新下载位置,默认保存位置为程序所在目录")
        ToolTip(self.number_of_downloads_entry, "此处设置选择分类下载壁纸数量")
        ToolTip(self.select_all_btn, "此处选择全部分类")

        loger.info(f"电脑壁纸窗口组件设置提示")

    def get_save_to_path(self):
        save_path = filedialog.askdirectory(initialdir="./",
                                            parent=self,
                                            title="选择保存目录")

        if save_path in ["", None]:
            loger.info(f"未选择目录,忽略")
            return
        else:
            self.save_path = save_path
            self.save_to_label.config(text=save_path)

    def confirm_download_button_callback(self):
        """
        注意:分类窗口和热门几个需要信息不一致
        确认下载回调
        """
        download_id_list, download_name_list = self.download_page_frame.get_select_btn()
        loger.info(f"提交按照选择下载")

    def select_all_callback(self):
        """
        注意:分类窗口和热门几个需要信息不一致
        全选回调
        """
        download_id_list, download_name_list = self.download_page_frame.get_all_btn()
        loger.info(f"提交按照选择下载")
