# -*- coding: UTF-8 -*-
# 2023/11/26 23:31
import os

import requests
from tools.get_configer import my_configer
from tools.get_logger import my_loger

configer = my_configer()
logger = my_loger()


class computer_tool:
    def __init__(self):
        self.get_class()

    def get_class(self):
        """
        获取分类,并获取分类页下首张图作为封面,全部存到self.class_id_cover_url_name_save_path_list
        """
        class_url = "http://wallpaper.apc.360.cn/index.php?c=WallPaper&a=getAllCategoriesV2&from=360chrome&adult=false&first=1&order=hot"
        response = requests.get(class_url).json()
        logger.info(f"电脑壁纸请求分类结果:{response}")
        # 截取id和名字
        self.class_id_name_list = [[class_info["id"], class_info["name"]] for class_info in response["data"]]

        # 判断目录是否存在
        if not os.path.exists("./cache/computer_cover"):
            os.mkdir("./cache/computer_cover")

        # 遍历获取所有分类的id 封面图 分类名

        # 包含待下载的分类[id, cover_img_url, name]的二元数组
        self.class_id_cover_url_name_save_path_list = list()
        for class_id_name in self.class_id_name_list:
            class_cover_img_save_path = f"./cache/computer_cover/{class_id_name[0]}.jpg"
            class_page_url = f"http://wallpaper.apc.360.cn/index.php?c=WallPaper&a=getAppsByCategory&cid={class_id_name[0]}&start=0&count=1&from=360chrome"
            class_page_response = requests.get(class_page_url).json()
            logger.info(f"获取{class_id_name}首张图单页页请求结果:{class_page_response}")

            class_cover_img_url = class_page_response["data"][0]["img_1024_768"]
            logger.info(f"获取{class_id_name}封面图url:{class_cover_img_url}")

            self.class_id_cover_url_name_save_path_list.append([class_id_name[0], class_cover_img_url, class_id_name[1], class_cover_img_save_path])

    def save_img_class(self, class_info, cover_img_url):
        """
        检测分类图片下载情况,若未下载则主动下载缓存
        """
        r = requests.get(cover_img_url)
        response = r.content

        with open(f"./cache/computer_cover/{class_info[0]}.jpg", "wb") as f:
            f.write(response)

        r.close()

        logger.info(f"class_id:{class_info}封面图保存成功")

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
        logger.info(f"分类ID:{class_id},每页{page_sum}张,第{pageNo}页请求结果:{response}")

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

        logger.info(f"截取分类ID:{class_id},每页{page_sum}张,第{pageNo}页结果:{img_list}")
        return img_list
