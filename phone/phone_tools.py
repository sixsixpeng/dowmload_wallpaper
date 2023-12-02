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
             "img_tag": "-".join(img_info["tag"]),
             "img_urls":
                 {
                     "thumb": img_info["thumb"],  # 预览350*540
                     "img": img_info["img"],  # 标准大小1080*1920
                     "preview": img_info["preview"]  # 最大2000*300,存在损坏的
                 }
             } for img_info in response["res"]["vertical"]
        ]

        loger.info(f"分页请求,分类ID:{class_id},每页{page_num}张,从{skip_sum}起当页最终处理分类请求结果:{page_img_infolist1}")

        nonlocal all_page_img_info_list
        all_page_img_info_list += page_img_infolist1

    all_page_img_info_list = list()
    _get_page_img(skip_no * 3)
    _get_page_img(skip_no * 3 + 1)
    _get_page_img(skip_no * 3 + 2)

    loger.info(f"获取分类下图片最终请求结果,分类ID:{class_id},每页{page_num}张,从{skip_no * page_num * 3}起当前页最终处理分类请求结果:{all_page_img_info_list}")

    return all_page_img_info_list


def get_new_img(page_num: int, skip_no: int):
    """
    根据接口返回指定数量的最新壁纸
    :param page_num: 每页数量
    :param skip_sum: 跳过数量,
    """

    def _get_new_img(_skip_no):
        skip_sum = _skip_no * page_num
        nonlocal new_img_info_list

        new_url = f"http://service.picasso.adesk.com/v1/vertical/vertical?limit={page_num}&skip={skip_sum}&adult=false&first=1&order=new"
        response = requests.get(new_url).json()
        loger.info(f"分页请求最新壁纸,每页{page_num}张,从{skip_sum}起当页请求结果:{response}")

        _new_img_infolist = [
            {"img_name": f'{"_".join(img_info["tag"])}_{img_info["id"]}.jpg',
             "img_id": img_info["id"],
             "img_tag": "-".join(img_info["tag"]),
             "img_urls":
                 {
                     "thumb": img_info["thumb"],  # 预览350*540
                     "img": img_info["img"],  # 标准大小1080*1920
                     "preview": img_info["preview"]  # 最大2000*300,存在损坏的
                 }
             } for img_info in response["res"]["vertical"]
        ]

        loger.info(f"分页请求最新壁纸,每页{page_num}张,从{skip_sum}起当页处理结果:{_new_img_infolist}")
        new_img_info_list += _new_img_infolist

    new_img_info_list = list()
    _get_new_img(skip_no * 3)
    _get_new_img(skip_no * 3 + 1)
    _get_new_img(skip_no * 3 + 2)

    loger.info(f"请求最新壁纸,每页{page_num}张,从{skip_no * page_num * 3}起当前页最终处理分类请求结果:{new_img_info_list}")

    return new_img_info_list


def get_hot_img(page_num: int, skip_no: int):
    """
    根据接口返回指定数量的最新壁纸
    :param page_num: 每页数量
    :param skip_sum: 跳过页数
    """

    def _get_new_img(_skip_no):
        skip_sum = _skip_no * page_num
        nonlocal hot_img_info_list
        hot_url = f"http://service.picasso.adesk.com/v1/vertical/vertical?limit={page_num}&skip={skip_sum}&adult=false&first=1&order=hot"
        response = requests.get(hot_url).json()
        loger.info(f"分页请求热门壁纸,每页{page_num}张,从{skip_sum}起当页请求结果:{response}")

        _hot_img_info_list = [
            {"img_name": f'{"_".join(img_info["tag"])}_{img_info["id"]}.jpg',
             "img_id": img_info["id"],
             "img_tag": "-".join(img_info["tag"]),
             "img_urls":
                 {
                     "thumb": img_info["thumb"],  # 预览350*540
                     "img": img_info["img"],  # 标准大小1080*1920
                     "preview": img_info["preview"]  # 最大2000*300,存在损坏的
                 }
             } for img_info in response["res"]["vertical"]
        ]
        loger.info(f"分页请求热门壁纸,每页{page_num}张,从{skip_sum}起当页处理结果:{_hot_img_info_list}")

        hot_img_info_list += _hot_img_info_list

    hot_img_info_list = list()
    _get_new_img(skip_no * 3)
    _get_new_img(skip_no * 3 + 1)
    _get_new_img(skip_no * 3 + 2)

    loger.info(f"热门壁纸,每页{page_num}张,从{page_num * skip_no * 3}起当前页最终处理分类请求结果:{hot_img_info_list}")
    return hot_img_info_list


def get_search_img(page_num: int, skip_no: int, search_keywords: str):
    """
    根据接口返回指定数量的最新壁纸
    :param page_num: 每页数量
    :param skip_no: 跳过页数
    :param search_keywords: 搜索关键字
    """

    def _get_search_img(_skip_no):
        skip_sum = _skip_no * page_num
        nonlocal search_img_info_list
        hot_url = f"http://so.picasso.adesk.com/v1/search/vertical/resource/{search_keywords}?limit={page_num}&channel=default&skip={skip_sum}&adult=false&first=0&order=new"
        response = requests.get(hot_url).json()
        loger.info(f"分页请求搜索壁纸关键字:{search_keywords},每页{page_num}张,从{skip_sum}起当页请求结果:{response}")

        _search_img_info_list = [
            {"img_name": f'{"_".join(img_info["tag"])}_{img_info["id"]}.jpg',
             "img_id": img_info["id"],
             "img_tag": "-".join(img_info["tag"]),
             "img_urls":
                 {
                     "thumb": img_info["thumb"],  # 预览350*540
                     "img": img_info["img"],  # 标准大小1080*1920
                     "preview": img_info["preview"]  # 最大2000*300,存在损坏的
                 }
             } for img_info in response["res"]["vertical"]
        ]
        loger.info(f"分页请求搜索壁纸关键字:{search_keywords},每页{page_num}张,从{skip_sum}起当前页最终处理分类请求结果:{search_img_info_list}")

        search_img_info_list += _search_img_info_list

    search_img_info_list = list()
    _get_search_img(skip_no * 3)
    _get_search_img(skip_no * 3 + 1)
    _get_search_img(skip_no * 3 + 2)

    loger.info(f"搜索壁纸关键字:{search_keywords},每页{page_num}张,从{page_num * skip_no * 3}起最终处理分类请求结果:{search_img_info_list}")
    return search_img_info_list
