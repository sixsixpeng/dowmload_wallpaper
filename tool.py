# -*- coding: UTF-8 -*-
# 2023/11/19 17:34
from os.path import isfile
import sys
from loguru import logger
import requests
import configparser
import os
import threading
from tkinter import Label, Toplevel
from typing import Literal


class Balloon:
    """
    自定义气泡类
    """

    def __init__(self,
                 widget,
                 text: str = "",
                 fg="white",
                 bg="skyblue",
                 justify: Literal["left", "center", "right"] = "left",
                 anchor: Literal["nw", "n", "ne", "w", "center", "e", "sw", "s", "se"] = "center",
                 x_offset: int = 0,
                 y_offset: int = 0,
                 show_width: int = 0,
                 follow: bool = True,
                 alpha: float = 0.95,
                 delayed=250,
                 topmost=True,
                 *args,
                 **kwargs):
        """
        导入Balloon类即可使用,传入widget参数即需要显示提示的组件。
            :param widget: 要提示的组件
            :param text: 提示的文字信息
            :param fg: 前景色默认"black",由于使用了ttk皮肤实际颜色可能会不对应
            :param bg:背景色,默认"SkyBlue",由于使用了ttk皮肤实际颜色可能会不对应
            :param justify:定义对齐方式,可选Literal["left", "center", "right"],默认为 "left"。
            :param anchor:文本或图像在背景内容区的位置,默认"w",可选Literal["nw", "n", "ne", "w", "center", "e", "sw", "s", "se"]
            :param x_offset: 显示提示左上角x坐标偏移量,>0向右,<0向左,默认0
            :param y_offset: 显示提示左上角y坐标偏移量,>0向下,默认有15的偏移量必须有偏移量否则当与鼠标处于同一位置会造成无法显示的问题
            :param show_width: 提示框宽度,以像素为单位,不更改字体缩放比例100%大概12个像素一个汉字
            :param alpha: 透明度,1.0表示不透明,0.0表示完全透明
            :param delayed: 移动时更新延时以毫秒为单位
            :param follow: 提示跟随移动,设置Ture时鼠标在指定组件内移动时会一直跟随,False则只会在进入时显示就不再跟随显示
            :param topmost: 窗口置顶,在主窗口已经置顶时需要添加此参数
            :param args: 其他更多参数参考tkinter.Label可传入参数
            :param kwargs: 其他更多参数参考Label可传入参数
        """
        self.text = text
        self.fg = fg
        self.bg = bg
        self.width = show_width
        self.justify = justify
        self.anchor = anchor
        self.args = args
        self.kwargs = kwargs

        self.top = None
        self.id = None
        self.follow = follow
        self.widget = widget
        self.alpha = alpha
        self.delayed = delayed  # 延时,毫秒
        self.topmost = topmost

        # xy坐标偏移量
        self.x_offset = x_offset
        self.y_offset = y_offset

        self.widget.bind('<Enter>', lambda x: self.enter())  # 进入控件区域
        self.widget.bind("<ButtonPress>", lambda x: self.leave())  # 按下任意鼠标按下消失
        self.widget.bind('<Leave>', lambda x: self.leave())  # 离开控件区域
        if self.follow:  # 跟随显示
            self.widget.bind("<Motion>", lambda x: self.move())  # 鼠标移动提示跟随

    def balloon_show(self):
        """显示toplevel"""
        if self.top:
            return

        self.updata_width()  # 显示前先更新宽度

        self.top = Toplevel(autostyle=False)
        self.top.attributes("-alpha", self.alpha)  # 透明度
        self.top.overrideredirect(True)  # 只保留窗口不要最小化关闭等
        self.top.attributes("-topmost", self.topmost)  # 置顶
        self.top.minsize(self.width, 30)  # 宽度最少需要240小于240不能居中

        # 偏移量默认居中
        x = self.widget.winfo_pointerx() + self.x_offset - self.width // 2
        if self.y_offset + 15 < 15:
            self.y_offset = 0
        y = self.widget.winfo_pointery() + self.y_offset + 15
        self.top.geometry(f"+{x}+{y}")

        balloon = Label(self.top,
                        text=self.text,
                        fg=self.fg,
                        bg=self.bg,
                        justify=self.justify,
                        anchor=self.anchor,
                        wraplength=self.width - 20,
                        autostyle=False,
                        *self.args, **self.kwargs)
        balloon.pack(fill="both", expand=1, ipadx=10, ipady=5)  # ipadx要等于wraplength的一半

    def updata_width(self):
        """根据文本大小自适应宽度"""
        if not self.width:
            test_long = len(self.text)
            if test_long <= 30:
                self.width = test_long * 12 + 20  # 每个字大概12,20是给宽度补充的
            elif test_long <= 90:
                self.width = 300
            elif 90 < test_long <= 250:
                self.width = test_long + 200
            else:
                self.width = 450

    def enter(self):
        self.schedule()

    def leave(self):
        self.unschedule()
        self.destroy_balloon()

    def schedule(self):
        self.unschedule()
        self.id = self.widget.after(self.delayed, self.balloon_show)

    def unschedule(self):
        show_id = self.id
        self.id = None
        if show_id:
            self.widget.after_cancel(show_id)

    def move(self):
        """移动提示框"""
        if self.top:
            x = self.widget.winfo_pointerx() + self.x_offset - self.width // 2
            if self.y_offset + 15 < 15:
                self.y_offset = 0
            y = self.widget.winfo_pointery() + self.y_offset + 15
            self.top.geometry(f"+{x}+{y}")

    def destroy_balloon(self):
        """取消气泡提示"""
        if self.top:
            self.top.destroy()
            self.top = None

    def updata_text(self, new_text, new_width=0):
        """
        更新文本并重新计算宽
        :param new_text: 要更新的文本
        :param new_width: 重置的宽度不设置默认0,则自动计算新宽度
        """
        self.text = new_text
        self.width = new_width  # 设置False才能重新计算高度

    def unballoon(self):
        """
        彻底取消气泡,再次使用需要重新调用Balloon
        重复调用会报AttributeError: 'Balloon' object has no attribute 'widget'
        """
        self.widget.unbind('<Enter>')  # 进入控件区域
        self.widget.unbind("<ButtonPress>")  # 按下任意鼠标按下消失
        self.widget.unbind('<Leave>')  # 离开控件区域
        if self.follow:  # 跟随显示
            self.widget.unbind("<Motion>")  # 鼠标移动提示跟随


class other_tool:
    @staticmethod
    def get_logger() -> logger:
        """
        返回日志器
        设置log,返回loger直接调用即可
        logger.trace("'trace'级别日志,严重度值5")
        logger.debug("'debug'级别日志,严重度值10")
        logger.info("'info'级别日志,严重度值20")
        logger.success("'success'级别日志,严重度值25")
        logger.warning("'warning'级别日志,严重度值30")
        logger.error("'error'级别日志,严重度值40")
        logger.critical("'critical'级别日志,严重度值50")
        """
        log_format = "<level> {time:YYYY-MM-DD HH:mm:ss.ms} | {level} | ThreadID-{thread} | {module}.{function}:{line} | {message} </level>"
        logger.remove()  # 先删除默认样式
        logger.add(sys.stdout, level=10, format=log_format, colorize=True)  # 输出到控制台,并设置输出最低为5，自定义日志颜色

        # 每天创建log文件,并设置最低输出为5
        logger.add("./log/run.log", rotation='00:00', level=5)
        return logger

    @staticmethod
    def get_configparser():
        """
        返回配置文件记录器
        """
        configer = configparser.ConfigParser()

        if isfile("./config.ini"):
            configer.read('./config.ini')
        else:
            configer.add_section("main")
            configer.set("main", "style", "cyborg")

            with open('config.ini', 'w') as w_ini:  # 将修改后的配置数据写回到文件中
                configer.write(w_ini)
        return configer

    @staticmethod
    def adaptive_layout():
        import tkinter as tk
        from tkinter.ttk import Button

        root = tk.Tk()

        root.grid_rowconfigure(0, weight=1)
        root.grid_columnconfigure(0, weight=1)

        def wedget_layout(n: int):
            row = 0
            for column in range(30):
                but = Button(root, text=f"{row}-{column}", command=lambda r1=row, r2=column: print(f"点击{r1}-{r2}"))  # 注意这里传值方法

                if column % n == 0 and column != 0:
                    row += 1

                print(f"{row}---{column % n}")

                but.grid(row=row, column=column % n, )

            # 修改所有行列拉伸权重
            for row_i in range(n):
                root.rowconfigure(row_i, weight=1, uniform=1)
            for colum_i in range(row):
                root.columnconfigure(colum_i, weight=1, uniform=1)

        wedget_layout(5)

        root.mainloop()


class multi_threaded_download:
    """
    在线程池进行独立下载
    """

    def __init__(self):
        pass

    def run(self):
        pass

    @staticmethod
    def download_img(url: str, save_path: str = os.getcwd()) -> None:
        """
        根据传入的图片地址,进行下载
        :param url: 图片url
        :param save_path: 保存路径
        """
        pass


class computer_tool:
    def __init__(self):
        self.logger = other_tool.get_logger()
        self.get_class()

    def get_class(self):
        """
        请求并处理后返回手机图片对应分类id和名称
        """
        class_url = "http://wallpaper.apc.360.cn/index.php?c=WallPaper&a=getAllCategoriesV2&from=360chrome&adult=false&first=1&order=hot"
        response = requests.get(class_url).json()
        self.logger.info(f"电脑壁纸请求分类结果:{response}")

        class_list = [(class_info["id"], class_info["name"]) for class_info in response["data"]]
        self.logger.info(f"截取分类id和名字列表:{class_list}")

        self.class_list = class_list

        return class_list

    def get_page_img(self, class_id: str, pageNo: int, page_sum: int = 2):
        """
        根据类别id和页码获取对应分页所有图片地址
        :param class_id: 分类id
        :param pageNo: 页码
        :param page_sum: 单页图片数
        :return: 返回分页图片信息
        """
        class_page_url = f"http://wallpaper.apc.360.cn/index.php?c=WallPaper&a=getAppsByCategory&cid={class_id}&start={page_sum * pageNo}&count={page_sum}&from=360chrome"
        response = requests.get(class_page_url).json()
        self.logger.info(f"分类ID:{class_id},每页{page_sum}张,第{pageNo}页请求结果:{response}")

        img_list = [
            {
                "img_tag": f"{img_info['utag']}_{img_info['class_id']}_{img_info['id']}".replace(" ", "_"),
                "img_url": {
                    f"img_{img_info['resolution']}": img_info["url"],
                    "img_1600_900": img_info["img_1600_900"],
                    "img_1440_900": img_info["img_1440_900"],
                    "img_1366_768": img_info["img_1366_768"],
                    "img_1280_800": img_info["img_1280_800"],
                    "img_1280_1024": img_info["img_1280_1024"],
                    "img_1024_768": img_info["img_1024_768"]
                }
            } for img_info in response["data"]]

        self.logger.info(f"截取分类ID:{class_id},每页{page_sum}张,第{pageNo}页结果:{img_list}")
        return img_list

    def get_class_cover(self):
        """
        根据获取的分类获取每个分类下第一张图的最小尺寸做为封面图返回
        """
        class_cover_list = dict()
        for class_info in self.class_list:
            class_page_url = f"http://wallpaper.apc.360.cn/index.php?c=WallPaper&a=getAppsByCategory&cid={class_info[0]}&start=0&count=1&from=360chrome"
            response = requests.get(class_page_url).json()

            logger.info(f"获取分类{class_info}下首张图请求返回:{response}")
            cover_img_url = response["data"][0]["img_1024_768"]
            class_cover_list[class_info] = cover_img_url
            logger.info(f"获取分类{class_info}下首张图处理结果:{cover_img_url}")

        logger.info(f"获取所有分类下首张图处理结果:{class_cover_list}")

        return class_cover_list


class phone_tool:
    def __init__(self):
        self.logger = other_tool.get_logger()
        self.get_class()

    def get_class(self):
        """
        请求并处理后返回电脑图片对应分类及其封面图
        """
        class_url = "http://service.picasso.adesk.com/v1/vertical/category?limit=30&skip=30&adult=false&first=1&order=hot"
        response = requests.get(class_url).json()
        self.logger.info(f"手机壁纸请求分类结果:{response}")

        class_list = [(class_info["name"], class_info["id"], class_info["cover"]) for class_info in response["res"]["category"]]
        self.logger.info(f"截取分类id、名字、封面图列表:{class_list}")

        self.class_list = class_list

        return class_list

    def get_page_img(self, class_id: str, page_num: int, skip_sum: int):
        """
        根据类别id和页码获取对应分页所有图片地址
        :param class_id: 分类id
        :param page_num: 每页数量数
        :param skip_sum: 跳过图片数,0起
        :return: 返回图片信息,其中thumb是预览图,
        """
        class_page_url = f"http://service.picasso.adesk.com/v1/vertical/category/{class_id}/vertical?limit={page_num}&skip={skip_sum}&adult=false&first=1&url=http://service.picasso.adesk.com/v1/vertical/category/4e4d610cdf714d2966000003/vertical&order=new"

        response = requests.get(class_page_url).json()
        self.logger.info(f"分类ID:{class_id},每页{page_num}张,从{skip_sum}起当页请求结果:{response}")

        page_img_infolist = [
            {"img_name": f'{"_".join(img_info["tag"])}_{img_info["id"]}.jpg',
             "img_info":
                 {
                     "thumb": img_info["thumb"],
                     "img": img_info["img"],
                     "preview": img_info["preview"]
                 }
             } for img_info in response["res"]["vertical"]
        ]

        logger.info(f"分类ID:{class_id},每页{page_num}张,从{skip_sum}起当页最终处理分类请求结果:{page_img_infolist}")

        return page_img_infolist

    def get_new_img(self, page_num: int, skip_sum: int):
        """
        根据接口返回指定数量的最新壁纸
        :param page_num: 每页数量,默认16
        :param skip_sum: 跳过数量,为page_num的整数倍
        """
        new_url = f"http://service.picasso.adesk.com/v1/vertical/vertical?limit={page_num}&skip={skip_sum}&adult=false&first=1&order=new"
        response = requests.get(new_url).json()
        self.logger.info(f"最新壁纸,每页{page_num}张,从{skip_sum}起当页请求结果:{response}")

        new_img_infolist = [
            {"img_name": f'{"_".join(img_info["tag"])}_{img_info["id"]}.jpg',
             "img_info":
                 {
                     "thumb": img_info["thumb"],
                     "img": img_info["img"],
                     "preview": img_info["preview"]
                 }
             } for img_info in response["res"]["vertical"]
        ]

        logger.info(f"最新壁纸,每页{page_num}张,从{skip_sum}起当页最终处理分类请求结果:{new_img_infolist}")
        return new_img_infolist

    def get_hot_img(self, page_num: int, skip_sum: int):
        """
        根据接口返回指定数量的最新壁纸
        :param page_num: 每页数量,默认16
        :param skip_sum: 跳过数量,为page_num的整数倍
        """
        new_url = f"http://service.picasso.adesk.com/v1/vertical/vertical?limit={page_num}&skip={skip_sum}&adult=false&first=1&order=hot"
        response = requests.get(new_url).json()
        self.logger.info(f"热门壁纸,每页{page_num}张,从{skip_sum}起当页请求结果:{response}")

        new_img_infolist = [
            {"img_name": f'{"_".join(img_info["tag"])}_{img_info["id"]}.jpg',
             "img_info":
                 {
                     "thumb": img_info["thumb"],
                     "img": img_info["img"],
                     "preview": img_info["preview"]
                 }
             } for img_info in response["res"]["vertical"]
        ]

        logger.info(f"热门壁纸,每页{page_num}张,从{skip_sum}起当页最终处理分类请求结果:{new_img_infolist}")
        return new_img_infolist

    def get_search_img(self, keywords, page_num: int, skip_sum: int):
        """
        根据关键词搜索,并返回处理后的结果
        搜索：
        :param keywords: 搜索关键词
        :param page_num: 每页数量,默认16
        :param skip_sum: 跳过数量,为page_num的整数倍
        """
        search_url = f"http://so.picasso.adesk.com/v1/search/vertical/resource/{keywords}?limit={page_num}&channel=default&skip={skip_sum}&adult=false&first=0&order=new"
        response = requests.get(search_url).json()
        self.logger.info(f"搜索壁纸关键字:{keywords},每页{page_num}张,从{skip_sum}起当页请求结果:{response}")

        search_img_infolist = [
            {"img_name": f'{"_".join(img_info["tag"])}_{img_info["id"]}.jpg',
             "img_info":
                 {
                     "thumb": img_info["thumb"],
                     "img": img_info["img"],
                     "preview": img_info["preview"]
                 }
             } for img_info in response["res"]["vertical"]
        ]

        logger.info(f"搜索壁纸关键字:{keywords},每页{page_num}张,从{skip_sum}起当页最终处理分类请求结果:{search_img_infolist}")
        return search_img_infolist


if __name__ == '__main__':
    # comp = computer_tool()
    # comp.get_class()
    # comp.get_page_img("6", 10, 30)
    # comp.get_class_cover()

    phone = phone_tool()
    # phone.get_class()
    # phone.get_page_img("4e4d610cdf714d2966000001", 3, 2)
    phone.get_new_img(3, 2)
    phone.get_search_img("美女", 3, 2)
