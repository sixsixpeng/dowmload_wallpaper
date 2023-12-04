# -*- coding: UTF-8 -*-
# 2023/11/19 17:02
import os
from tkinter.filedialog import askdirectory
from ttkbootstrap import Toplevel, Button, Frame, Label, IntVar
from ttkbootstrap.tooltip import ToolTip
from phone.class_page import class_page
from phone.phone_top_frame import phone_top_frame
from phone.hot_page import hot_page
from phone.new_page import new_page
from phone.search_page import search_page
from tools.img_tool import set_pil_img
from phone.phone_tools import phone_tool
from tools.get_configer import my_configer
from tools.get_logger import get_logger
from tools.input_validation import int_placeholder_Entry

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
        self.hot_btn_img = set_pil_img("./img/hot.png", (30, 30))
        self.hot_btn = Button(self.btn_frame, image=self.hot_btn_img, compound='bottom', text="热门")

        # 最新
        self.new_btn_img = set_pil_img("./img/new.png", (30, 30))
        self.new_btn = Button(self.btn_frame, image=self.new_btn_img, compound='bottom', text="最新")

        # 搜索按钮
        self.search_btn_img = set_pil_img("./img/search.png", (30, 30))
        self.search_btn = Button(self.btn_frame, image=self.search_btn_img, compound='bottom', text="搜一搜")

        # 确认下载按钮
        self.confirm_download_button_img = set_pil_img("./img/confirm.png", (30, 30))
        self.confirm_download_button = Button(self.btn_frame, text="确认下载", image=self.confirm_download_button_img, compound='bottom')

        # 全部下载
        self.select_all_btn_img = set_pil_img("./img/select_all.png", (30, 30))
        self.select_all_btn = Button(self.btn_frame, text="下载所有分类", image=self.select_all_btn_img, compound='bottom')

        # 下载数量
        self.number_of_downloads = IntVar(self, 100)
        self.number_of_downloads_entry = int_placeholder_Entry(self.btn_frame, placeholder="在此填写选择分类下载数量", textvariable=self.number_of_downloads, width=6)

        # 保存按钮,保存label
        self.save_path = os.path.abspath('./')
        self.save_to_button_img = set_pil_img("./img/set_save_path.png", (30, 30))
        self.save_to_button = Button(self.btn_frame, text="保存至", image=self.save_to_button_img, compound='bottom')
        self.save_to_label = Label(self.btn_frame, text=self.save_path)

        # 下载分类布局--------------------------------------------------------------------------
        self.img_class_frame = phone_top_frame(self.class_id_cover_url_name_save_path_list,
                                               line_num=3,
                                               master=self.phone_frame)

    def setlayout(self):
        """
        组件布局
        """
        self.phone_frame.place(relx=0, rely=0, relwidth=1, relheight=1)

        self.btn_frame.place(relx=0, rely=0, relwidth=1, relheight=0.11)
        self.img_class_frame.place(relx=0, rely=0.11, relwidth=1, relheight=0.89)

        self.hot_btn.pack(side="left", padx=10)
        self.new_btn.pack(side="left", padx=10)
        self.search_btn.pack(side="left", padx=10)
        self.confirm_download_button.pack(side="left", padx=10)
        self.select_all_btn.pack(side="left", padx=10)
        self.number_of_downloads_entry.pack(side="left", padx=10)
        self.save_to_button.pack(side="left", padx=10)
        self.save_to_label.pack(side="left", padx=10)

        self.update()

    def setCallback(self):
        """
        设置组件回调方法
        """
        # 统一设置分类按钮回调
        for class_btn in self.img_class_frame.download_page_btn_list:
            _title = getattr(class_btn, "class_name")

            class_btn.bind("<Double-Button-1>", lambda x, title=_title: class_page(x,  # 分类按钮方便获取分类信息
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

        self.save_to_button.config(command=self.get_save_to_path)
        self.confirm_download_button.config(command=self.confirm_download_button_callback)
        self.select_all_btn.config(command=self.select_all_callback)

        loger.info(f"电脑壁纸窗口组件设置回调")

    def setBalloon(self):
        """

        :return:
        """
        ToolTip(self.confirm_download_button, "点击此处提交下载,会根据选择分类、设置数量、保存位置进行自动下载")
        ToolTip(self.save_to_button, "点击更新下载位置,默认保存位置为程序所在目录")
        ToolTip(self.number_of_downloads_entry, "此处设置每个分类下载壁纸数量,选择下载所有分类也会以此处设置为准进行下载")
        ToolTip(self.select_all_btn, "点击效果同选择所有分类后点击确认下载")

        loger.info(f"电脑壁纸窗口组件设置提示")

    def get_save_to_path(self):
        save_path = askdirectory(initialdir="./",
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
        download_id_list, download_name_list = self.img_class_frame.get_select_btn()
        loger.info(f"提交按照选择下载")

    def select_all_callback(self):
        """
        注意:分类窗口和热门几个需要信息不一致
        全选回调
        """
        download_id_list = self.img_class_frame.get_all_btn()
        loger.info(f"提交按照选择下载")
