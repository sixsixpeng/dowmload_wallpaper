# -*- coding: UTF-8 -*-
# 2023/11/29 20:35
"""
所有分类直接梭哈下载
"""
from ttkbootstrap import Toplevel
from tools.get_configer import my_configer
from tools.get_logger import my_loger

configer = my_configer().configer
loger = my_loger().loger


class phone_class_download(Toplevel):
    """
    指定分类下载弹出窗口
    """

    def __init__(self, btn, *args, **kwargs):
        """
        根据传入的btn和master生成分类图片展示窗口
        :param btn: 选择的class信息,btn本身可以通过getattr(btn, property)方式获取,class_id和class_name
        :param master: 分类下图片窗口父对象
        :param args: Toplevel参数
        :param kwargs: Toplevel参数
        """
        super().__init__(*args, **kwargs)
        self.class_id = getattr(btn, "class_id")
        self.class_name = getattr(btn, "class_name")

        self.pre_operation()
        self.Toplevel_init()
        self.setupUI()
        self.setlayout()
        self.setCallback()
        self.setBalloon()

    def pre_operation(self):
        pass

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


if __name__ == '__main__':
    pass
