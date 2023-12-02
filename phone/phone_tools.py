# -*- coding: UTF-8 -*-
# 2023/11/26 23:32
import os
import requests
from tools.get_configer import my_configer
from tools.get_logger import get_logger

configer = my_configer()
loger = get_logger()


class phone_tool:
    def __init__(self):
        self.get_class()

    def get_class(self):
        """
        请求并处理后返回手机图片对应分类id和名称,后根据获取的分类获取每个分类下第一张图的最小尺寸做为封面图返回
        返回
        """
        # 请求分类预处理分类结果
        class_url = "http://service.picasso.adesk.com/v1/vertical/category?limit=30&skip=30&adult=false&first=1&order=hot"
        response = requests.get(class_url).json()
        loger.info(f"手机壁纸请求分类结果:{response}")

        # 截取id和名字
        self.class_id_cover_url_name_save_path_list = [[class_info["id"], class_info["cover"], class_info["name"], os.path.abspath(f"./cache/phone_cover/{class_info['id']}.jpg")] for class_info in response["res"]["category"]]

        loger.info(f"手机壁纸分类处理结果:{self.class_id_cover_url_name_save_path_list}")


def get_page_img(class_id: str, page_num: int, skip_no: int):
    """
    根据类别id和页码获取对应分页所有图片地址
    :param class_id: 分类id
    :param page_num: 每页数量数
    :param skip_sum: 跳过图片数,0起
    :return: 返回图片信息,其中thumb是预览图,
    """

    def _get_page_img(_skip_no):
        skip_sum = _skip_no * page_num
        nonlocal all_page_img_info_list
        class_page_url = f"http://service.picasso.adesk.com/v1/vertical/category/{class_id}/vertical?limit={page_num}&skip={skip_sum}&adult=false&first=1&url=http://service.picasso.adesk.com/v1/vertical/category/4e4d610cdf714d2966000003/vertical&order=new"

        response = requests.get(class_page_url).json()
        loger.info(f"指定分类按页请求 分类ID:{class_id},每页{page_num}张,从{skip_sum}张起,url:{class_page_url}当页请求结果:{response}")

        page_img_infolist1 = [
            {"img_name": f'{"_".join(img_info["tag"])}_{img_info["id"]}.jpg',
             "img_id": img_info["id"],
             "img_urls":
                 {
                     "thumb": img_info["thumb"],  # 预览350*540
                     "img": img_info["img"],  # 标准大小1080*1920
                     "preview": img_info["preview"]  # 最大2000*300,存在损坏的
                 }
             } for img_info in response["res"]["vertical"]
        ]

        loger.info(f"半页请求,分类ID:{class_id},每页{page_num}张,从{skip_sum}起当页最终处理分类请求结果:{page_img_infolist1}")

        nonlocal all_page_img_info_list
        all_page_img_info_list += page_img_infolist1

    all_page_img_info_list = list()
    _get_page_img(skip_no * 3)
    _get_page_img(skip_no * 3 + 1)
    _get_page_img(skip_no * 3 + 2)

    loger.info(f"获取分类下图片最终请求结果,分类ID:{class_id},每页{page_num}张,从{skip_no * page_num * 2}起当页最终处理分类请求结果:{all_page_img_info_list}")

    return all_page_img_info_list


def get_new_img(page_num: int, skip_sum: int):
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
         "img_id": img_info["id"],
         "img_urls":
             {
                 "thumb": img_info["thumb"],  # 预览350*540
                 "img": img_info["img"],  # 标准大小1080*1920
                 "preview": img_info["preview"]  # 最大2000*300,存在损坏的
             }
         } for img_info in response["res"]["vertical"]
    ]

    loger.info(f"最新壁纸,每页{page_num}张,从{skip_sum}起当页最终处理分类请求结果:{new_img_infolist}")
    return new_img_infolist


def get_hot_img(page_num: int, skip_sum: int):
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
         "img_id": img_info["id"],
         "img_urls":
             {
                 "thumb": img_info["thumb"],  # 预览350*540
                 "img": img_info["img"],  # 标准大小1080*1920
                 "preview": img_info["preview"]  # 最大2000*300,存在损坏的
             }
         } for img_info in response["res"]["vertical"]
    ]

    loger.info(f"热门壁纸,每页{page_num}张,从{skip_sum}起当页最终处理分类请求结果:{new_img_infolist}")
    return new_img_infolist


def get_search_img(keywords, page_num: int, skip_sum: int):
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
         "img_id": img_info["id"],
         "img_urls":
             {
                 "thumb": img_info["thumb"],  # 预览350*540
                 "img": img_info["img"],  # 标准大小1080*1920
                 "preview": img_info["preview"]  # 最大2000*300,存在损坏的
             }
         } for img_info in response["res"]["vertical"]
    ]

    loger.info(f"搜索壁纸关键字:{keywords},每页{page_num}张,从{skip_sum}起当页最终处理分类请求结果:{search_img_infolist}")
    return search_img_infolist
