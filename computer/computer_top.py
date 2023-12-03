# -*- coding: UTF-8 -*-
# 2023/11/19 17:03
from ttkbootstrap.tooltip import ToolTip
from ttkbootstrap import Toplevel, Button, Frame
from tools.img_tool import set_pil_img
from computer.class_scrolledframe import class_computer_scrolledframe
from computer.computer_tools import computer_tool
from computer.class_download_page import class_download_page
from computer.class_page import computer_class_page
from tools.get_configer import my_configer
from tools.get_logger import get_logger

configer = my_configer()
loger = get_logger()


class computer_wallpaper(Toplevel, computer_tool):
    """
    电脑壁纸
    """

    def __init__(self, *args, **kwargs):
        Toplevel.__init__(self, *args, **kwargs)
        computer_tool.__init__(self)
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
        self.computer_frame = Frame(self)
        self.btn_frame = Frame(self.computer_frame)

        # 下载按钮
        self.class_downnload_btn_img = set_pil_img("./img/download.png", (25, 25))
        self.class_downnload_btn = Button(self.btn_frame, image=self.class_downnload_btn_img, text="按分类批量下载", compound='bottom')

        # 下载分类布局
        self.img_class_frame = class_computer_scrolledframe(cover_type="computer_cover",
                                                            master=self.computer_frame,
                                                            line_num=3,
                                                            class_id_cover_url_name_save_path_list=self.class_id_cover_url_name_save_path_list)

        loger.info(f"电脑壁纸窗口组件创建")

    def setlayout(self):
        """
        组件布局
        """
        self.computer_frame.place(relx=0, rely=0, relwidth=1, relheight=1)

        self.btn_frame.place(relx=0, rely=0, relwidth=1, relheight=0.08)
        self.img_class_frame.place(relx=0, rely=0.1, relwidth=1, relheight=0.94)

        self.class_downnload_btn.pack(side="left", padx=0)

        self.update()

        loger.info(f"电脑壁纸窗口组件布局")

    def setCallback(self):
        """
        设置组件回调方法
        """
        # 统一设置分类按钮回调
        for class_btn in self.img_class_frame.class_btn_list:
            _title = getattr(class_btn, "btn_name")
            class_btn.bind("<ButtonRelease-1>", lambda x, title=_title: computer_class_page(x,  # 分类按钮方便获取分类信息
                                                                                            self,  # 子窗口子对象
                                                                                            title,  # 窗口标题
                                                                                            resizable=(False, True)
                                                                                            ))

        self.class_downnload_btn.config(command=lambda: class_download_page(self.class_id_cover_url_name_save_path_list,
                                                                            master=self,
                                                                            title="电脑分类批量下载",
                                                                            resizable=(True, True)
                                                                            ))

        loger.info(f"电脑壁纸窗口组件设置回调")

    def setBalloon(self):
        """
        设置组件提示气泡
        """
        ToolTip(self.class_downnload_btn, "点击此处进入按照分类批量下载模式,点击下方分类可进入指定分类细选")

        loger.info(f"电脑壁纸窗口组件设置提示")


if __name__ == '__main__':
    pass
