# -*- coding: UTF-8 -*-
# 2023/11/19 17:02
import os
from tkinter.filedialog import askdirectory
from ttkbootstrap import Toplevel, Button, Frame, Label
from ttkbootstrap.tooltip import ToolTip

from phone.class_page import class_page
from phone.hot_page import hot_page
from phone.new_page import new_page
from phone.search_page import search_page
from tools.img_tool import set_pil_img
from phone.class_page_frame import class_page_frame
from phone.class_download_page import class_download_page
from phone.phone_tools import phone_tool
from tools.get_configer import my_configer
from tools.get_logger import get_logger

configer = my_configer()
loger = get_logger()


class phone_wallpaper(Toplevel, phone_tool):
    """
    水平壁纸
    """

    def __init__(self, *args, **kwargs):
        Toplevel.__init__(self, *args, **kwargs)
        phone_tool.__init__(self)
        self.root = kwargs["master"]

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
        self.place_window_center()  # 窗口居中

    def setupUI(self):
        """
        创建组件
        """
        self.phone_frame = Frame(self)
        self.btn_frame = Frame(self.phone_frame)

        # 热门
        self.hot_btn_img = set_pil_img("./img/hot.png", (25, 25))
        self.hot_btn = Button(self.btn_frame, image=self.hot_btn_img, compound='bottom', text="热门")

        # 最新
        self.new_btn_img = set_pil_img("./img/new.png", (25, 25))
        self.new_btn = Button(self.btn_frame, image=self.new_btn_img, compound='bottom', text="最新")

        # 搜索按钮
        self.search_btn_img = set_pil_img("./img/search.png", (25, 25))
        self.search_btn = Button(self.btn_frame, image=self.search_btn_img, compound='bottom', text="搜一搜")

        # 分类批量下载按钮
        self.class_downnload_btn_img = set_pil_img("./img/download.png", (25, 25))
        self.class_downnload_btn = Button(self.btn_frame, image=self.class_downnload_btn_img, text="分类批量下载", compound='bottom')

        # 下载分类布局
        self.img_class_frame = class_page_frame(cover_type="phone_cover",
                                                master=self.phone_frame,
                                                line_num=3,
                                                class_id_cover_url_name_save_path_list=self.class_id_cover_url_name_save_path_list)

    def setlayout(self):
        """
        组件布局
        """
        self.phone_frame.place(relx=0, rely=0, relwidth=1, relheight=1)

        self.btn_frame.place(relx=0, rely=0, relwidth=1, relheight=0.08)
        self.img_class_frame.place(relx=0, rely=0.1, relwidth=1, relheight=0.94)

        self.hot_btn.pack(side="left")
        self.new_btn.pack(side="left", padx=5)
        self.search_btn.pack(side="left", padx=5)
        self.class_downnload_btn.pack(side="left", padx=5)

        self.update()

    def setCallback(self):
        """
        设置组件回调方法
        """
        # 统一设置分类按钮回调
        for class_btn in self.img_class_frame.class_btn_list:
            _title = getattr(class_btn, "btn_name")

            class_btn.bind("<ButtonRelease-1>", lambda x, title=_title: class_page(x,  # 分类按钮方便获取分类信息
                                                                                   title,  # 窗口标题
                                                                                   self,  # 子窗口子对象
                                                                                   resizable=(False, True)
                                                                                   ))

        # 热门按钮回调
        self.hot_btn.bind("<ButtonRelease-1>", lambda x: hot_page(x,  # 分类按钮方便获取分类信息
                                                                  "热门",  # 窗口标题
                                                                  self,  # 子窗口子对象
                                                                  resizable=(False, True)  # 窗口调整策略只允许垂直方向
                                                                  ))

        # 最新按钮回调
        self.new_btn.bind("<ButtonRelease-1>", lambda x: new_page(x,  # 分类按钮方便获取分类信息
                                                                  "最新",  # 窗口标题
                                                                  self,  # 子窗口子对象
                                                                  resizable=(False, True)  # 窗口调整策略只允许垂直方向
                                                                  ))

        # 搜索按钮回调
        self.search_btn.bind("<ButtonRelease-1>", lambda x: search_page(x,  # 分类按钮方便获取分类信息
                                                                        "搜索",  # 窗口标题
                                                                        self,  # 子窗口子对象
                                                                        resizable=(False, True)  # 窗口调整策略只允许垂直方向
                                                                        ))

        # 分类下载按钮回调
        self.class_downnload_btn.config(command=lambda: class_download_page(self.class_id_cover_url_name_save_path_list,
                                                                            master=self,
                                                                            title="电脑分类批量下载",
                                                                            resizable=(True, True)
                                                                            ))

        loger.info(f"电脑壁纸窗口组件设置回调")

    def setBalloon(self):
        """

        :return:
        """
        ToolTip(self.class_downnload_btn, "点击此处进入按照分类批量下载模式,点击下方分类可进入指定分类细选")
