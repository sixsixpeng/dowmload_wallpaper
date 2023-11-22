# -*- coding: UTF-8 -*-
# 2023/11/19 17:02
from ttkbootstrap import Toplevel
from tool import other_tool, Balloon, phone_tool

logger = other_tool.get_logger()


class phone_wallpaper(Toplevel, phone_tool):
    """
    水平壁纸
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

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

        pass

    def setlayout(self):
        """
        组件布局
        """

        pass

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
