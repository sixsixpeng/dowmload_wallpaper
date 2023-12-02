# -*- coding: UTF-8 -*-
# 2023/11/26 23:43
import os
from ttkbootstrap import Toplevel, Frame, Button, Label, Entry, IntVar
from ttkbootstrap.dialogs.dialogs import Querybox
from phone.check_button_scrolledframe import check_button_scrolledframe
from phone.phone_tools import get_search_img
from tools.get_configer import my_configer
from tools.get_logger import get_logger
from tools.img_tool import set_pil_img

configer = my_configer()
loger = get_logger()


class search_page(Toplevel):
    """
    指定分类下载弹出窗口
    [
        {"img_name": f'{"_".join(img_info["tag"])}_{img_info["id"]}.jpg',
         "img_id": img_info["id"],
         "img_url":
             {
                 "thumb": img_info["thumb"],  # 预览350*540
                 "img": img_info["img"],  # 标准大小1080*1920
                 "preview": img_info["preview"]  # 最大2000*300,存在损坏的
             }
         } for img_info in response["res"]["vertical"]
    ]

    btn_img_id = getattr(btn, "btn_img_id")
    btn_img_url = getattr(btn, "btn_img_url")
    btn_name = getattr(btn, "btn_name")
    btn_cover_save_path = getattr(btn, "btn_cover_save_path")
    """

    def __init__(self, event, title, *args, **kwargs):
        """
        根据传入的btn和master生成分类图片展示窗口
        :param btn: 选择的class信息,btn本身可以通过getattr(btn, property)方式获取,class_id和class_name
        :param master: 分类下图片窗口父对象
        :param args: Toplevel参数
        :param kwargs: Toplevel参数
        """
        super().__init__(*args, **kwargs)

        self.master = event.widget
        self.title = title

        self.page_no = IntVar(self, 0)
        self.page_sum = 40  # 获取三倍这个数字,超出50后一页返回30
        self.search_keywords = ""  # 当前搜索关键字

        self.Toplevel_init()
        self.setupUI()
        self.setlayout()
        self.setCallback()
        self.setBalloon()

    def Toplevel_init(self):
        self.grab_set()  # 设置为模态窗口
        self.place_window_center()  # 居中
        self.wm_title(f"{self.title}")
        self.minsize(1250, 900)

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

        # 搜索
        self.search_button_img = set_pil_img("./img/search.png", (50, 50))
        self.search_button = Button(self.download_info_frame, text="点击输入搜索", image=self.search_button_img, compound='bottom')

        # 确认下载按钮
        self.confirm_download_button_img = set_pil_img("./img/confirm.png", (50, 50))
        self.confirm_download_button = Button(self.download_info_frame, text="确认下载", image=self.confirm_download_button_img, compound='bottom')

        # 保存按钮,保存label
        self.save_path = os.path.abspath('./')
        self.save_to_button_img = set_pil_img("./img/set_save_path.png", (50, 50))
        self.save_to_button = Button(self.download_info_frame, text="保存至", image=self.save_to_button_img, compound='bottom')
        self.save_to_label = Label(self.download_info_frame, text=self.save_path)

        # 预览空间___________________________________________________________________________________
        self.class_page_frame = check_button_scrolledframe(line_num=5,
                                                           img_url_save_path_list=get_search_img(0, 0, self.search_keywords),
                                                           master=self.class_frame)

    def setlayout(self):
        # 几个主空间布局
        self.class_frame.place(relx=0, rely=0, relwidth=1, relheight=1)
        self.download_info_frame.place(relx=0, rely=0, relwidth=1, relheight=0.1)
        self.class_page_frame.place(relx=0, rely=0.1, relwidth=1, relheight=0.9)

        # 按钮布局
        self.last_but.pack(side="left", padx=15)
        self.next_but.pack(side="left", padx=15)
        self.skip_page_button.pack(side="left", padx=3)
        self.skip_page_Entry.pack(side="left", padx=3)
        self.search_button.pack(side="left", padx=15)
        self.confirm_download_button.pack(side="left", padx=15)
        self.save_to_button.pack(side="left", padx=3)
        self.save_to_label.pack(side="left", padx=3)

    def setCallback(self):
        self.next_but.config(command=self.display_next_page)
        self.last_but.config(command=self.display_last_page)
        self.skip_page_button.config(command=self.skip_specify_page)

        self.search_button.config(command=self.get_search_keywords)

    def setBalloon(self):
        pass

    def display_next_page(self):
        self.page_no.set(self.page_no.get() + 1)
        next_class_page_frame = check_button_scrolledframe(line_num=5,
                                                           img_url_save_path_list=get_search_img(self.page_sum, self.page_no.get(), self.search_keywords),
                                                           master=self.class_frame)
        self.class_page_frame.place_forget()
        self.class_page_frame.destroy()
        self.class_page_frame = next_class_page_frame
        self.class_page_frame.place(relx=0, rely=0.1, relwidth=1, relheight=0.9)

        self.update()

    def display_last_page(self):
        self.page_no.set(self.page_no.get() - 1)
        last_class_page_frame = check_button_scrolledframe(line_num=5,
                                                           img_url_save_path_list=get_search_img(self.page_sum, self.page_no.get(), self.search_keywords),
                                                           master=self.class_frame)
        self.class_page_frame.place_forget()
        self.class_page_frame.destroy()
        self.class_page_frame = last_class_page_frame
        self.class_page_frame.place(relx=0, rely=0.1, relwidth=1, relheight=0.9)
        self.update()

    def skip_specify_page(self):
        specify_class_page_frame = check_button_scrolledframe(line_num=5,
                                                              img_url_save_path_list=get_search_img(self.page_sum, self.page_no.get(), self.search_keywords),
                                                              master=self.class_frame)
        self.class_page_frame.place_forget()
        self.class_page_frame.destroy()
        self.class_page_frame = specify_class_page_frame
        self.class_page_frame.place(relx=0, rely=0.1, relwidth=1, relheight=0.9)
        self.update()

    def get_search_keywords(self):
        """
        获取关键字并刷新
        """
        new_search_keywords = Querybox.get_string(prompt="请输入需要搜索的关键字", title="搜索", initialvalue=self.search_keywords, parent=self)

        if new_search_keywords in ["", self.search_keywords, None]:
            loger.info(f"关键词[{new_search_keywords}]输入无效,忽略请求")
            return

        else:
            loger.info(f"更换新的搜索关键词[{new_search_keywords}],更新标题,重置搜索页面")
            self.search_keywords = new_search_keywords
            self.page_no.set(0)
            self.wm_title(f"搜索-{self.search_keywords}")

            new_class_page_frame = check_button_scrolledframe(line_num=5,
                                                              img_url_save_path_list=get_search_img(self.page_sum, self.page_no.get(), self.search_keywords),
                                                              master=self.class_frame)
            self.class_page_frame.place_forget()
            self.class_page_frame.destroy()
            self.class_page_frame = new_class_page_frame
            self.class_page_frame.place(relx=0, rely=0.1, relwidth=1, relheight=0.9)
            self.update()
