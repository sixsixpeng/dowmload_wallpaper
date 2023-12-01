# -*- coding: UTF-8 -*-
# 2023/11/30 20:49
from threading import Thread
from ttkbootstrap.scrolled import ScrolledFrame
from ttkbootstrap import Checkbutton, BooleanVar
from computer.double_clicked_top import double_clicked_top
from computer.pool_download_preview_img import pool_download_computer_preview_img
from tools.get_configer import my_configer
from tools.get_logger import get_logger

configer = my_configer()
loger = get_logger()


class class_page_frame(ScrolledFrame):
    def __init__(self, line_num, img_url_save_path_list, **kwargs):
        super().__init__(**kwargs)

        self.master = kwargs["master"]
        self.line_num = line_num
        self.img_tag_id_urls_list = img_url_save_path_list

        """
        [
        {
            "img_tag": f"{img_info['utag']}_{img_info['class_id']}_{img_info['id']}".replace(" ", "_"),
            "img_id": f"{img_info['class_id']}_{img_info['id']}",
            "url_key_list":["img_1600_900",...],
            "img_url": {
                f"img_{img_info['resolution']}": img_info["url"],
                "img_1600_900": img_info["img_1600_900"],
                "img_1440_900": img_info["img_1440_900"],
                "img_1366_768": img_info["img_1366_768"],
                "img_1280_800": img_info["img_1280_800"],
                "img_1280_1024": img_info["img_1280_1024"],
                "img_1024_768": img_info["img_1024_768"]
            },...
            {
            }
        ]
        """

        self.class_page_btn_list = list()  # 生成的所有按钮
        self.autohide_scrollbar()

        self.add_img_class()

    def add_img_class(self):
        """
        以按钮图片形式添加图片到ScrolledFrame中
        :param img: 带图片信息的列表
        :return:
        """
        row = 0
        for column in range(len(self.img_tag_id_urls_list)):
            img_tag_id_urls = self.img_tag_id_urls_list[column]

            # 创建组件并给组件添加img_id、img_url、save_path属性方便后面异步使用
            btn_variable = BooleanVar()
            check_btn = Checkbutton(self, variable=btn_variable)

            # 绑定属性方便线程池调用
            setattr(check_btn, "variable", btn_variable)
            setattr(check_btn, "img_tag_id_urls", img_tag_id_urls)

            # 设置双击预览
            check_btn.bind("<Double-Button-1>", self.double_clicked)

            # 布局和拉伸策略
            if column % self.line_num == 0 and column != 0:
                row += 1
            check_btn.grid(row=row, column=column % self.line_num, ipadx=10, ipady=10)
            self.master.grid_rowconfigure(row, weight=1)
            self.master.grid_columnconfigure(column % self.line_num, weight=1)

            loger.info(f"批量生成多选按钮预览,按钮绑定信息:{img_tag_id_urls}")

            # 把生成的按钮加入按钮列表
            self.class_page_btn_list.append(check_btn)

        thread_pool_download_thred = Thread(target=pool_download_computer_preview_img, args=(self.class_page_btn_list,), daemon=True)
        thread_pool_download_thred.start()

    def get_select_btn(self):
        """
        获取当前所有已勾选的按钮列表
        """
        class_page_select_btn_list = list()
        for check_button in self.class_page_btn_list:
            button_select_state = getattr(check_button, "variable").get()
            if button_select_state:
                class_page_select_btn_list.append(check_button)

        return class_page_select_btn_list

    def double_clicked(self, event):
        """
        预览按钮双击回调
        """
        button = event.widget
        img_save_path = getattr(button, "save_path")
        double_clicked_top(img_save_path,
                           title=img_save_path,  # 窗口标题
                           resizable=(False, False)  # 拉伸策略
                           )
