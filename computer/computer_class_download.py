# -*- coding: UTF-8 -*-
# 2023/11/26 23:38
from ttkbootstrap import Toplevel
from tools.get_configer import my_configer
from tools.get_logger import my_loger

configer = my_configer()
loger = my_loger()

class computer_class_download(Toplevel):
    """
    选择分类梭哈下载弹出窗口
    """

    def __init__(self, *args, **kwargs):
        super().__init__(**kwargs)

        self.Toplevel_init()
        self.setupUI()
        self.setlayout()
        self.setCallback()
        self.setBalloon()

    def Toplevel_init(self):
        pass

    def setupUI(self):
        pass

    def setlayout(self):
        pass

    def setCallback(self):
        pass

    def setBalloon(self):
        pass
