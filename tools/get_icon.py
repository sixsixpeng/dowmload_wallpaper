# -*- coding: UTF-8 -*-
# 2023/12/7 22:40

import sys
from os.path import join, abspath


def __get_resource_path(relative_path):
    """
    根据传入相对路径获取资源路径
    在需要用到非py文件时用get_resource_path(path)替换原本直接使用相对路径方式即可
    此方法适用于，在进行pyinstaller打包加了-F参数情况，否则建议不使用此方法获得更小的包
    """
    if getattr(sys, 'frozen', False) and hasattr(sys, '_MEIPASS'):
        return join(sys._MEIPASS, relative_path)
    return join(abspath(""), relative_path)


computer = __get_resource_path("./img/computer.png")
confirm = __get_resource_path("./img/confirm.png")
download = __get_resource_path("./img/download.png")
error = __get_resource_path("./img/error.png")
home = __get_resource_path("./img/home.png")
hot = __get_resource_path("./img/hot.png")
last_page = __get_resource_path("./img/last_page.png")
logo = __get_resource_path("./img/logo.png")
logo_icon = __get_resource_path("./img/logo_icon.ico")
mobile_phone = __get_resource_path("./img/mobile_phone.png")
new = __get_resource_path("./img/new.png")
next_page = __get_resource_path("./img/next_page.png")
search = __get_resource_path("./img/search.png")
select_all = __get_resource_path("./img/select_all.png")
set_save_path = __get_resource_path("./img/set_save_path.png")
skip_page = __get_resource_path("./img/skip_page.png")
error = __get_resource_path("./img/error.png")
