# -*- coding: UTF-8 -*-
# 2023/12/1 17:05
import os
from win11toast import notify


def show_toast(message: str, title: str = "Error", icon_path="./img/error.png"):
    """
    通知方法,处理完成时调用展示通知的图片
    """
    notify(title,
           message,
           icon=os.path.abspath(icon_path)
           )


if __name__ == '__main__':
    show_toast(message="messagemessagemessagemessagemessagemessage")
