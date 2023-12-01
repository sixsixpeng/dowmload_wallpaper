# -*- coding: UTF-8 -*-
# 2023/12/1 17:05
from win11toast import notify


def show_toast(message: str, title: str = "Error", icon_path="../img/error.ico"):
    """
    通知方法,处理完成时调用展示通知的图片
    """
    image = {'src': icon_path, 'placement': 'hero'}  # 通知图片在上

    notify(title,
           message,
           # image=image,
           # duration="1000",
           icon=icon_path
           )


if __name__ == '__main__':
    show_toast(message="messagemessagemessagemessagemessagemessage")
