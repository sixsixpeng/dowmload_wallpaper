# -*- coding: UTF-8 -*-
# 2023/11/19 17:02

from ttkbootstrap import Toplevel, Button, Frame
from tools.img_tool import set_pil_img
from public_widget.class_scrolledframe import img_class_frame
from phone.phone_tools import phone_tool
from tools.get_configer import my_configer
from tools.get_logger import my_loger

configer = my_configer().configer
loger = my_loger().loger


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
        # self.grab_set()  # 设置窗口为模态窗口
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

        # 下载分类布局
        self.img_class_frame = img_class_frame(cover_type="phone_cover",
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

        self.update()

    def setCallback(self):
        """
        设置组件回调方法
        """
        pass

    def setBalloon(self):
        """

        :return:
        """
        pass
