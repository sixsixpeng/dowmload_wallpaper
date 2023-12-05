# -*- coding: UTF-8 -*-
# 2023/11/26 23:29
from PIL import Image
from PIL.ImageTk import PhotoImage as pil_PhotoImage

from tools.get_configer import my_configer
from tools.get_logger import get_logger

configer = my_configer()
loger = get_logger()


def set_pil_img(image_path: str, size: tuple):
    """
    根据提供的地址和尺寸,修改图像后返回对应btn_pil_PhotoImage,并给其他加上size和image_path属性
    :param image_path:
    :param size:
    :return:
    """
    btn_img = Image.open(image_path)
    btn_img.thumbnail(size=size)

    btn_pil_PhotoImage = pil_PhotoImage(btn_img)
    setattr(btn_pil_PhotoImage, "file_dir", image_path)
    setattr(btn_pil_PhotoImage, "size", size)
    return btn_pil_PhotoImage
