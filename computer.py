# -*- coding: UTF-8 -*-
# 2023/11/19 17:03
from PIL import Image
from PIL.ImageTk import PhotoImage as pil_PhotoImage
from ttkbootstrap import Toplevel, Button, Frame
from tool import other_tool, Balloon, computer_tool

logger = other_tool.get_logger()


class computer_wallpaper(Toplevel, computer_tool):
    """
    电脑壁纸
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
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
        self.grab_set()  # 设置窗口为模态窗口

    def setupUI(self):
        """
        创建组件
        """
        self.ribbon_frame = Frame()
        # 搜索按钮
        search_btn_img = Image.open("./img/search.png")
        search_btn_img.thumbnail(size=(25,25))
        self.search_btn_img = pil_PhotoImage(search_btn_img)
        self.search_btn = Button(self, image=self.search_btn_img, compound='bottom', text="搜搜")

        class_downnload_btn_img = Image.open("./img/download.png")
        class_downnload_btn_img.thumbnail(size=(25,25))
        self.class_downnload_btn_img = pil_PhotoImage(class_downnload_btn_img)
        self.class_downnload_btn = Button(self, image=self.class_downnload_btn_img, compound='bottom', text="梭哈")

    def setlayout(self):
        """
        组件布局
        """
        self.class_downnload_btn.grid(row=0, column=0, padx=5)
        self.search_btn.grid(row=0, column=1, padx=5)


        self.update()

    def setCallback(self):
        """
        设置组件回调方法
        """
        pass

    def setBalloon(self):
        """
        设置组件提示气泡
        """
        pass


if __name__ == '__main__':
    pass
