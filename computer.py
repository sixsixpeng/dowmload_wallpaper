# -*- coding: UTF-8 -*-
# 2023/11/19 17:03
from ttkbootstrap import Toplevel
from tool import other_tool, Balloon, computer_tool

logger = other_tool.get_logger()


class computer_wallpaper(Toplevel, computer_tool):
    """
    电脑壁纸
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.windows_init()
        self.setupUI()
        self.setlayout()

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

        self.setlayout()

    def setlayout(self):
        """
        组件布局
        """

        pass


if __name__ == '__main__':
    pass
