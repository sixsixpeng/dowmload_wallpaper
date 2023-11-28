# -*- coding: UTF-8 -*-
# 2023/11/26 23:32
import os
import requests
from tools.get_configer import my_configer
from tools.get_logger import my_loger

configer = my_configer().configer
loger = my_loger().loger


class phone_tool:
    def __init__(self):

        self.get_class()

    def get_class(self):
        """
        请求并处理后返回手机图片对应分类id和名称,后根据获取的分类获取每个分类下第一张图的最小尺寸做为封面图返回
        返回
        """
        class_url = "http://service.picasso.adesk.com/v1/vertical/category?limit=30&skip=30&adult=false&first=1&order=hot"
        response = requests.get(class_url).json()
        loger.info(f"手机壁纸请求分类结果:{response}")
        # 截取id和名字
        self.class_list = [[class_info["id"], class_info["name"], class_info["cover"]] for class_info in response["res"]["category"]]

        # 判断目录是否存在
        if not os.path.exists("./cache/phone_cover"):
            os.mkdir("./cache/phone_cover")

        for class_info in self.class_list:
            if not os.path.isfile(f"./cache/phone_cover/{class_info[0]}.jpg"):
                with requests.get(class_info[2]) as r:
                    response = r.content
                    with open(f"./cache/phone_cover/{class_info[0]}.jpg", "wb") as f:
                        f.write(response)

                    loger.info(f"{class_info}封面图保存成功")

            else:
                loger.info(f"{class_info} 封面图已经缓存,跳过。")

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
        loger.info(f"分类ID:{class_id},每页{page_num}张,从{skip_sum}起当页请求结果:{response}")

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

        loger.info(f"分类ID:{class_id},每页{page_num}张,从{skip_sum}起当页最终处理分类请求结果:{page_img_infolist}")

        return page_img_infolist

    def get_new_img(self, page_num: int, skip_sum: int):
        """
        根据接口返回指定数量的最新壁纸
        :param page_num: 每页数量,默认16
        :param skip_sum: 跳过数量,为page_num的整数倍
        """
        new_url = f"http://service.picasso.adesk.com/v1/vertical/vertical?limit={page_num}&skip={skip_sum}&adult=false&first=1&order=new"
        response = requests.get(new_url).json()
        loger.info(f"最新壁纸,每页{page_num}张,从{skip_sum}起当页请求结果:{response}")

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

        loger.info(f"最新壁纸,每页{page_num}张,从{skip_sum}起当页最终处理分类请求结果:{new_img_infolist}")
        return new_img_infolist

    def get_hot_img(self, page_num: int, skip_sum: int):
        """
        根据接口返回指定数量的最新壁纸
        :param page_num: 每页数量,默认16
        :param skip_sum: 跳过数量,为page_num的整数倍
        """
        new_url = f"http://service.picasso.adesk.com/v1/vertical/vertical?limit={page_num}&skip={skip_sum}&adult=false&first=1&order=hot"
        response = requests.get(new_url).json()
        loger.info(f"热门壁纸,每页{page_num}张,从{skip_sum}起当页请求结果:{response}")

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

        loger.info(f"热门壁纸,每页{page_num}张,从{skip_sum}起当页最终处理分类请求结果:{new_img_infolist}")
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
        loger.info(f"搜索壁纸关键字:{keywords},每页{page_num}张,从{skip_sum}起当页请求结果:{response}")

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

        loger.info(f"搜索壁纸关键字:{keywords},每页{page_num}张,从{skip_sum}起当页最终处理分类请求结果:{search_img_infolist}")
        return search_img_infolist
