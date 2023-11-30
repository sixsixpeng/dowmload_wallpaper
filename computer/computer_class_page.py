# -*- coding: UTF-8 -*-
# 2023/11/26 23:41
from ttkbootstrap import Toplevel, Frame, Button
from public_widget.class_page_frame import class_page_frame
from computer.computer_tools import get_page_img
from tools.get_configer import my_configer
from tools.get_logger import get_logger
from tools.img_tool import set_pil_img

configer = my_configer()
loger = get_logger()


class computer_class_page(Toplevel):
    """
    指定分类下载弹出窗口
    """

    def __init__(self, event, master, title, *args, **kwargs):
        """
        根据传入的btn和master生成分类图片展示窗口
        :param btn: 选择的class信息,btn本身可以通过以下方式获取分类信息
            getattr(btn, "btn_img_id")
            getattr(btn, "btn_img_url")
            getattr(btn, "btn_name")
            getattr(btn, "btn_cover_save_path")
        :param master: 分类下图片窗口父对象
        :param args: Toplevel参数
        :param kwargs: Toplevel参数
        """
        super().__init__(master=master, title=title, *args, **kwargs)
        self.master = event.widget
        self.class_id = getattr(self.master, "btn_img_id")
        self.class_name = getattr(self.master, "btn_name")
        loger.info(f"打开了[{self.class_name}]窗口, 分类ID:{self.class_id}")

        self.Toplevel_init()
        self.setupUI()
        self.setlayout()
        self.setCallback()
        self.setBalloon()

    def Toplevel_init(self):
        self.grab_set()  # 设置为模态窗口
        self.place_window_center()  # 居中

        self.minsize(1500, 900)

    def setupUI(self):
        # 空间布局组件
        self.class_frame = Frame(self)
        self.download_info_frame = Frame(self.class_frame)

        # 操作按钮
        # 上一页
        # 下一页
        self.next_but_img = set_pil_img("./img/next_page.png", (50, 50))
        self.next_but = Button(self.download_info_frame, text="下一页", image=self.next_but_img, compound='bottom')

        # 指定分页
        # 保存按钮,保存label
        # 确认下载按钮

        # 预览空间
        self.class_page_frame = class_page_frame(line_num=5,
                                                 img_url_save_path_list=get_page_img(self.class_id, 0, 40),
                                                 master=self.class_frame)

    def setlayout(self):
        # 几个主空间布局
        self.class_frame.place(relx=0, rely=0, relwidth=1, relheight=1)
        self.download_info_frame.place(relx=0, rely=0, relwidth=1, relheight=0.1)
        self.class_page_frame.place(relx=0, rely=0.1, relwidth=1, relheight=0.9)

        # 按钮布局
        # self.next_but.place(relx=0, rely=0, relwidth=0.05, relheight=1)
        self.next_but.place(relx=0, rely=0, relwidth=1, relheight=1)

    def setCallback(self):
        pass

    def setBalloon(self):
        pass
