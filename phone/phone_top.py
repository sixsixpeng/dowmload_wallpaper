# -*- coding: UTF-8 -*-
# 2023/11/19 17:02
import os
from tkinter.filedialog import askdirectory
from ttkbootstrap import Toplevel, Button, Frame, Label
from phone.class_page import phone_class_page
from tools.img_tool import set_pil_img
from phone.class_scrolledframe import class_computer_scrolledframe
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
        self.place_window_center()  # 窗口居中
        self.minsize(910, 800)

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
        self.search_btn_img = set_pil_img("./img/Search.png", (25, 25))
        self.search_btn = Button(self.btn_frame, image=self.search_btn_img, compound='bottom', text="搜搜")

        # 下载按钮
        self.class_downnload_btn_img = set_pil_img("./img/download.png", (25, 25))
        self.class_downnload_btn = Button(self.btn_frame, image=self.class_downnload_btn_img, text="梭哈", compound='bottom')

        # 选择保存目录按钮
        self.save_path_btn_img = set_pil_img("./img/set_save_path.png", (25, 25))
        self.save_path_btn = Button(master=self.btn_frame, text="设置下载目录", image=self.save_path_btn_img, compound='bottom')
        self.save_path_label = Label(master=self.btn_frame, text=os.path.abspath("./"))

        # 下载分类布局
        self.img_class_frame = class_computer_scrolledframe(cover_type="phone_cover",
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
        self.save_path_btn.pack(side="left", padx=5)
        self.save_path_label.pack(side="left", padx=5)

        self.update()

    def setCallback(self):
        """
        设置组件回调方法
        """
        # 统一设置分类按钮回调
        for class_btn in self.img_class_frame.class_btn_list:
            _title = getattr(class_btn, "btn_name")

            class_btn.bind("<ButtonRelease-1>", lambda x, title=_title: phone_class_page(x,  # 分类按钮方便获取分类信息
                                                                                         self,  # 子窗口子对象
                                                                                         title,  # 窗口标题
                                                                                         resizable=(False, True)
                                                                                         ))
        self.save_path_btn.config(command=self.select_save_path)

        loger.info(f"电脑壁纸窗口组件设置回调")

    def setBalloon(self):
        """

        :return:
        """
        pass

    def select_save_path(self):
        """
        设置保存位置回调方法
        """
        self.save_path = askdirectory(initialdir="./", title="选择目录", parent=self)
        if self.save_path == "":
            self.save_path = os.path.abspath("./")
        self.save_path_label.config(text=os.path.abspath(self.save_path))

        loger.info(f"电脑壁纸选择保存目录,最终处理后地址L{self.save_path}")
