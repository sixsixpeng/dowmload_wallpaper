# -*- coding: UTF-8 -*-
# 2023/11/26 23:41
import os
from ttkbootstrap import Toplevel, Frame, Button, Label, Entry, IntVar
from computer.class_page_frame import class_page_frame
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
        self.page_no = IntVar(self, 0)  # 每页100张最大74
        self.page_sum = 100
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

        # 操作按钮___________________________________________________________________________________
        # 上一页
        self.last_but_img = set_pil_img("./img/last_page.png", (50, 50))
        self.last_but = Button(self.download_info_frame, text="上一页", image=self.last_but_img, compound='bottom')
        # 下一页
        self.next_but_img = set_pil_img("./img/next_page.png", (50, 50))
        self.next_but = Button(self.download_info_frame, text="下一页", image=self.next_but_img, compound='bottom')

        # 指定分页
        self.skip_page_button_img = set_pil_img("./img/skip_page.png", (50, 50))
        self.skip_page_button = Button(self.download_info_frame, text="跳转至", image=self.skip_page_button_img, compound='bottom')
        self.skip_page_Entry = Entry(self.download_info_frame, textvariable=self.page_no)

        # 确认下载按钮
        self.confirm_download_button_img = set_pil_img("./img/confirm.png", (50, 50))
        self.confirm_download_button = Button(self.download_info_frame, text="确认下载", image=self.confirm_download_button_img, compound='bottom')

        # 保存按钮,保存label
        self.save_path = os.path.abspath('./')
        self.save_to_button_img = set_pil_img("./img/set_save_path.png", (50, 50))
        self.save_to_button = Button(self.download_info_frame, text="保存至", image=self.save_to_button_img, compound='bottom')
        self.save_to_label = Label(self.download_info_frame, text=self.save_path)

        # 预览空间___________________________________________________________________________________
        self.class_page_frame = class_page_frame(line_num=5,
                                                 img_url_save_path_list=get_page_img(self.class_id, self.page_no.get(), self.page_sum),
                                                 master=self.class_frame)

    def setlayout(self):
        # 几个主空间布局
        self.class_frame.place(relx=0, rely=0, relwidth=1, relheight=1)
        self.download_info_frame.place(relx=0, rely=0, relwidth=1, relheight=0.1)
        self.class_page_frame.place(relx=0, rely=0.1, relwidth=1, relheight=0.9)

        # 按钮布局
        # self.last_but.place(relx=0, rely=0.1, relwidth=0.1, relheight=0.8)
        # self.next_but.place(relx=0.12, rely=0.1, relwidth=0.1, relheight=0.8)
        self.last_but.pack(side="left", padx=15)
        self.next_but.pack(side="left", padx=15)
        self.skip_page_button.pack(side="left", padx=3)
        self.skip_page_Entry.pack(side="left", padx=3)
        self.confirm_download_button.pack(side="left", padx=15)
        self.save_to_button.pack(side="left", padx=3)
        self.save_to_label.pack(side="left", padx=3)

    def setCallback(self):
        self.next_but.config(command=self.display_next_page)
        self.last_but.config(command=self.display_last_page)
        self.skip_page_button.config(command=self.skip_specify_page)

    def setBalloon(self):
        pass

    def display_next_page(self):
        self.page_no.set(self.page_no.get() + 1)
        next_class_page_frame = class_page_frame(line_num=5,
                                                 img_url_save_path_list=get_page_img(self.class_id, self.page_no.get(), self.page_sum),
                                                 master=self.class_frame)

        self.class_page_frame.place_forget()
        self.class_page_frame.destroy()
        self.class_page_frame = next_class_page_frame
        self.class_page_frame.place(relx=0, rely=0.1, relwidth=1, relheight=0.9)

        self.update()

    def display_last_page(self):
        self.page_no.set(self.page_no.get() - 1)
        last_class_page_frame = class_page_frame(line_num=5,
                                                 img_url_save_path_list=get_page_img(self.class_id, self.page_no.get(), self.page_sum),
                                                 master=self.class_frame)

        self.class_page_frame.place_forget()
        self.class_page_frame.destroy()
        self.class_page_frame = last_class_page_frame
        self.class_page_frame.place(relx=0, rely=0.1, relwidth=1, relheight=0.9)

        self.update()

    def skip_specify_page(self):
        last_class_page_frame = class_page_frame(line_num=5,
                                                 img_url_save_path_list=get_page_img(self.class_id, self.page_no.get(), self.page_sum),
                                                 master=self.class_frame)

        self.class_page_frame.place_forget()
        self.class_page_frame.destroy()
        self.class_page_frame = last_class_page_frame
        self.class_page_frame.place(relx=0, rely=0.1, relwidth=1, relheight=0.9)

        self.update()
