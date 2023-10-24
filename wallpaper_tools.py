# coding = utf-8
# File basic information: HI —> 2021/10/10 18:07 —> PyCharm
# File: My-Notes -> wallpaper_tools.py
import json
import os
import random
import retry
import requests
from random import choice


class phone_wallpaper:
    """
    手机壁纸所有分类：
    http://service.picasso.adesk.com/v1/vertical/category?limit=30&skip=30&adult=false&first=1&order=hot
    limit:资源数量，分类最多14个，?后面无用参数可删除

    指定分类下资源获取：
    http://service.picasso.adesk.com/v1/vertical/category/分类id(JSON[res][category][index][id])/vertical?limit=16&skip=0&adult=false&first=1
    文字分类：http://service.picasso.adesk.com/v1/vertical/category/5109e04e48d5b9364ae9ac45/vertical?limit=16&skip=0&adult=false&first=1
    分类id来源于分类请求中
    limit表示获取资源数，skip表示跳过资源数。
    limit单页最大49，例:第一页：limit=30&skip=0	第二页limit=30&skip=30   第三页limit=30&skip=60
    """

    def __init__(self):
        self.sort_url = "http://service.picasso.adesk.com/v1/vertical/category?limit=14"
        self.page_url = "http://service.picasso.adesk.com/v1/vertical/category/{}/vertical?limit=30&skip={}"

    @retry.retry(tries=5)
    def r_all_class(self):
        """请求所有分类内容，返回json.loads()后的字典"""
        r = requests.get(self.sort_url)
        # print(f"所有分类原始字典已处理，详情如下\n{json.loads(r.content.decode())}\n\n")
        json_str = json.loads(r.content.decode())
        return json_str

    @classmethod
    def extract_sort(cls, json_str: dict):
        """处理总分类字典，返回包含ename/rname/name/cover/id等信息字典、键为分类rename值、值为其余信息"""
        sort_dict = dict()
        for i in range(len(json_str["res"]["category"])):
            sort_ename = json_str["res"]["category"][i]["ename"]
            sort_rname = json_str["res"]["category"][i]["rname"]
            sort_name = json_str["res"]["category"][i]["name"]
            sort_cover = json_str["res"]["category"][i]["cover"]
            sort_id = json_str["res"]["category"][i]["id"]
            print(f"正在提取并合并分类信息： {sort_ename}\t\t{sort_rname}\t\t{sort_name}\t\t{sort_id}\t\t封面图: {sort_cover}")

            pic_message = {"ename": sort_ename,
                           "name": sort_name,
                           "cover": sort_cover,
                           "id": sort_id}
            sort_dict[sort_rname] = pic_message
        print(f"所有分类处理后字典如下\n{sort_dict}\n\n")
        return sort_dict

    @staticmethod
    def show_claaa(sort_dict):
        """打印所有分类名,参数为extract_sort()返回分类字典"""
        # 所有键即为分类列表.打印所有分类供选择
        print("所有分类信息如下")
        sort_dict_key_list = list(sort_dict)
        for i in sort_dict_key_list:
            print(i, end="     ")
        print()

    @staticmethod
    def check_folder(sort_name):
        """校验目录，没有则创建。校验3层 D:/wallpaper_download/phone_wallpaper/{sort_name}"""
        if not os.path.exists(f"D:/wallpaper_download/phone_wallpaper/{sort_name}"):
            if not os.path.exists("D:/wallpaper_download/phone_wallpaper"):
                if not os.path.exists("D:/wallpaper_download"):
                    os.mkdir("D:/wallpaper_download")
                os.mkdir("D:/wallpaper_download/phone_wallpaper")
            os.mkdir(f"D:/wallpaper_download/phone_wallpaper/{sort_name}")

    @staticmethod
    def dow_png(img_url, sort_name, img_name):
        """下载方法，传入图片url/分类名/图片名(名不用加。jpg)
        下载目录：D:/wallpaper_download/phone_wallpaper/{sort_name}/{img_name}"""
        r = requests.get(img_url)
        file_path = f"D:/wallpaper_download/phone_wallpaper/{sort_name}/{img_name}.jpg"

        with open(file_path, "wb") as f:
            f.write(r.content)
        print(f"{file_path}\t\t保存成功")

    @staticmethod
    def download_quality_transform(download_quality):
        """下载图片质量转换返实际列选择表"""
        if download_quality == 1:
            download_quality = ["img"]
        elif download_quality == 3:
            download_quality = ["preview"]
        elif download_quality == 5:
            download_quality = ["wp"]
        elif download_quality == 4:
            download_quality = ["img", "preview"]
        elif download_quality == 6:
            download_quality = ["img", "wp"]
        elif download_quality == 8:
            download_quality = ["preview", "wp"]
        elif download_quality == 9:
            download_quality = ["img", "preview", "wp"]
        else:
            raise KeyError(download_quality)
        return download_quality

    def ask_user(self, sort_dict):
        """入参为extract_class()方法的所有分类的列表,询问用户要下载的数据，返回所选下载分类、下载页数、下载图片质量
            返回：
                download_sort_name分类名称：返回用户选择的分类，返回一个列表。
                max_page页数：一页30张，根据需要选择几页
                download_quality图片质量 ：img<preview=wp
                    可选质量：img=1  preview=3   wp=5，可两个相加表示下载两个
        """

        download_sort_name = input("请选择要爬取分类，输入大写ALL全选，多个以中文逗号分开！不输入随机选择一个分类。\n")
        max_page = input("要搞几页？每个页30张，所选分类统一指定页数\n 输入自然数,不输入默认下载1页,30张，速度取决于网速和磁盘性能。\n")
        download_quality = input(
            "选择要下载图片质量:\n\timg  <  wp  <  preview\n\t可选质量：img=1\tpreview=3\twp=5，可两个相加表示下载两个,不选默认preview\n")

        # 处理下载质量
        if download_quality == "":
            download_quality = 5
        else:
            download_quality = int(download_quality)
        download_quality = self.download_quality_transform(download_quality)

        # 处理需要的页数
        if max_page == "":
            max_page = 1
        else:
            max_page = int(max_page)
        print(f"您选择了{max_page}页！")

        # 去除输入内容中的空格，以中文逗号进行分割得到分类列表
        download_sort_name = ((download_sort_name.replace(",", "，")).replace(" ", "")).split("，")
        # 处理并输入最终选择分类名
        list_of_classKey = list(sort_dict)
        if len(download_sort_name) == 1 and download_sort_name[0] == "":
            download_sort_name = choice(list_of_classKey)
            print(f"系统随机选择了”{download_sort_name}“,爬取数量为{max_page}页")
            download_sort_name = [download_sort_name]

        elif len(download_sort_name) == 1 and download_sort_name[0] == "ALL":
            print(f"你作死的选择了所有分类,爬取数量为{max_page}页")
            download_sort_name = list_of_classKey

        else:
            print(f"你选择了{len(download_sort_name)}个分类,爬取{max_page}页，选择分类如下：")
            for i in range(len(download_sort_name)):
                print(f"{download_sort_name[i]}", end="\t\t")
            print()

        return download_sort_name, max_page, download_quality

    def run_downloads(self, download_sort_name, max_page, download_quality, sort_dict):
        """入参为ask_user（）返回内容和extract_sort（）返回分类字典
        遍历下载分类
            根据下载页数，生成下载页码，生成下载页
            遍历下载下载页
                遍历下载质量
                提取下载信息
                调用下载方法,下载保存
        """
        # 遍历下载分类
        for sort_name in download_sort_name:
            # 根据下载页数，生成下载页码，生成下载页
            pages_list = [str(i * 30) for i in range(max_page)]
            page_url_list = [self.page_url.format(sort_dict[sort_name]["id"], page) for page in pages_list]
            self.check_folder(sort_name)
            print("准备进行下载,下载完成将自动退出！")
            print(f"准备下载第{download_sort_name.index(sort_name) + 1}个分类 {sort_name} 共{len(download_sort_name)}个分类！")
            # 遍历下载下载页
            for page_url in page_url_list:
                print(f"准备下载第{page_url_list.index(page_url) + 1}页：{page_url}")
                r = requests.get(page_url)
                page_message = json.loads(r.content)
                # 遍历下载质量
                for quality in download_quality:
                    print(f"准备下载 {quality} 质量图片")
                    for pic_message in page_message["res"]["vertical"]:
                        # 提取下载信息
                        pic_url = pic_message[quality]
                        img_name = f"{sort_name}-{quality}-{pic_message['id']}"
                        # 调用下载方法,下载保存
                        self.dow_png(pic_url, sort_name, img_name)


class desktop_wallpaper:
    """
    横屏壁纸
    横屏分类列表：http://wallpaper.apc.360.cn/index.php?c=WallPaper&a=getAllCategoriesV2&from=360chrome&adult=false&first=1&order=hot
    http://wallpaper.apc.360.cn/index.php?c=WallPaper&a=getAllCategoriesV2

    4K专区：http://wallpaper.apc.360.cn/index.php?c=WallPaper&a=getAppsByCategory&cid=36&start=0&count=16&from=360chrome
    两张图片：http://p5.qhimg.com/bdr/__85/t010a296dc6c849e841.jpg
    http://p6.qhimg.com/bdr/__85/t017b95ee854e7da6d2.jpg
    """

    def __init__(self):
        self.start_url = "http://wallpaper.apc.360.cn/index.php?c=WallPaper&a=getAllCategoriesV2"
        self.sort_url = "http://wallpaper.apc.360.cn/index.php?c=WallPaper&a=getAppsByCategory&cid={}&start={}&count=30"

    # 1、根据url请求所有分类，得到json.loads(所有分类原始信息)
    def r_All_sort(self):
        """请求总分类，返回分类原始json字典"""
        r = requests.get(self.start_url)
        # print(f"分类原始信息处理后如下\n{json.loads(r.content)}\n")
        return json.loads(r.content)

    # 2、处理得到的原始json字典，保留id/name,得到一个包含{name:id, name:id}的字典，共18个作为分类字典。
    @staticmethod
    def sort_IdName(sort_dict):
        sort_message_dict = dict()
        for sort_message in sort_dict["data"]:
            sort_id = sort_message["id"]
            sort_name = sort_message["name"]
            # print(f"{sort_name}:{sort_id}\t已加入可下载目录")
            sort_message_dict[sort_name] = sort_id
        # print(f"所有分类信息处理后如下\n\n{sort_message_dict}")
        return sort_message_dict

    # 3、打印所有分类，询问用户，需要下载分类、下载页数、下载尺寸信息
    @staticmethod
    def show_sort(sort_message_dict):
        print("所有分类信息如下：")
        for sort in sort_message_dict.keys():
            print(f"{sort}", end="     ")
        print()

    @staticmethod
    def show_download_message():
        """打印下载提示"""
        print("\n\n下载说明：\n"
              "\t如上所示共有18个分类,根据提示分类信息输入想要下载分类,如下载“爱情美图,风景大片“,下载多个以逗号进行分割，全选输入大写英文“ALL“。不选系统默认随机选择一个分类\n"
              "\t图片共有8种质量可供选择，质量具如下："
              "\turl = url_thumb = url_mid > img_1600_900  > img_1440_900  > img_1366_768  > img_1280_800  img_1280_1024"
              "\t给以上8种质量，分别数字代号1-8，比如需要下载 img_1600_900 和 url 输入“1,4”,多个以逗号进行分割，全选输入大写英文“ALL”，不选默认下载“url”\n"
              "\t下载页数：图片以分页形式进行下载，每页30张请根据提示,输入下载的页数即可。不选默认下载1页 = 30张\n")

    @staticmethod
    def picture_quality_replacement(download_resolution):
        if "1" in download_resolution:
            download_resolution[download_resolution.index("1")] = "url"
        if "2" in download_resolution:
            download_resolution[download_resolution.index("2")] = "url_thumb"
        if "3" in download_resolution:
            download_resolution[download_resolution.index("3")] = "url_mid"
        if "4" in download_resolution:
            download_resolution[download_resolution.index("4")] = "img_1600_900"
        if "5" in download_resolution:
            download_resolution[download_resolution.index("5")] = "img_1440_900"
        if "6" in download_resolution:
            download_resolution[download_resolution.index("6")] = "img_1366_768"
        if "7" in download_resolution:
            download_resolution[download_resolution.index("7")] = "img_1280_800"
        if "8" in download_resolution:
            download_resolution[download_resolution.index("8")] = "img_1280_1024"
        return download_resolution

    # 4、处理询问信息设置默认值（默认随机选一个分类，多个分类以列表返回、默认下载3页、尺寸信息）
    def ask_user(self, sort_message_dict):
        """处理询问信息设置默认值（默认随机选一个分类，多个分类以列表返回、默认下载3页、尺寸信息）分类和质量返回数组"""
        self.show_download_message()

        self.show_sort(sort_message_dict)
        download_sort = input("请选择下载分类\n")
        picture_quality = input("请选择下载图片质量\n")
        download_Pages = input("请选择下载页数\n")

        # 处理分类数据
        if download_sort == "":
            download_sort = [random.choice(list(sort_message_dict))]
        else:
            download_sort = ((download_sort.replace(",", "，")).replace(" ", "")).split("，")
            if download_sort[0] == "ALL":
                download_sort = list(sort_message_dict)
        print("分类确定下载", end="  ")
        for i in download_sort:
            print(i, end="\t\t")
        print()

        # 处理下载质量数据
        if picture_quality == "":
            download_resolution = ["url"]
        else:
            download_resolution = ((picture_quality.replace(",", "，")).replace(" ", "")).split("，")
            if download_resolution[0] == "ALL":
                download_resolution = ["1", "2", "3", "4", "5", "6", "7", "8"]
        # 替换数字代码为实际对应内容
        download_resolution = self.picture_quality_replacement(download_resolution)
        print("图片质量确定下载", end="  ")
        for i in download_resolution:
            print(i, end="\t\t")
        print()

        # 处理下载页数
        if download_Pages == "":
            download_Pages = 1
        else:
            download_Pages = int(download_Pages)

        return download_sort, download_resolution, download_Pages

    # 5-1、准备下载方法，下载方法传入文件名、分类名称图片url只负责下载。
    @staticmethod
    def download_pic(pic_name, sort_name, pic_url):
        """默认下载D:/wallpaper_download/desktop_wallpaper/{folder_name}/{pic_name}/.jpg pic_name入参不用传入.jpg"""
        r = requests.get(pic_url)
        file_path = f"D:/wallpaper_download/desktop_wallpaper/{sort_name}/{pic_name}.jpg"

        with open(file_path, "wb") as f:
            f.write(r.content)
        print(file_path, "\t\t保存成功")

    # 5-3、准备下载目录校验方法，目前默认目录为"D:/wallpaper_download/desktop_wallpaper/{sort_name}",分别检查两层目录无则创建,默认传入类名sort_name

    @staticmethod
    def check_folder(sort_name):
        """校验目录，没有则创建。校验3层 D:/wallpaper_download/desktop_wallpaper/{sort_name}"""
        if not os.path.exists(f"D:/wallpaper_download/desktop_wallpaper/{sort_name}"):
            if not os.path.exists("D:/wallpaper_download/desktop_wallpaper"):
                if not os.path.exists("D:/wallpaper_download"):
                    os.mkdir("D:/wallpaper_download")
                os.mkdir("D:/wallpaper_download/desktop_wallpaper")
            os.mkdir(f"D:/wallpaper_download/desktop_wallpaper/{sort_name}")

    # 6、准备下载
    def count_download(self, download_sort, picture_quality, download_Pages, sort_message_dict):
        """合并下载：传入ask_user()返回的下载类别、下载质量、下载数和处理后的所有类字典"""
        # 6-1、遍历所选分类1   ，判断"D:/wallpaper_download/desktop_wallpaper/{sort_name}"
        for sort_name in download_sort:
            self.check_folder(sort_name)
            print("准备开始下载，下载完成后自动退出！")
            print(f"\n\n准备下载第{download_sort.index(sort_name) + 1}个分类\t{sort_name}")

            # 6-2、根据所选页码批量生成不同页url,遍历url
            page_list = [download_Pages * 30 + 1 for download_Pages in range(download_Pages)]
            page_url_list = [self.sort_url.format(sort_message_dict[sort_name], page) for page in page_list]
            print("分页url已生成，详情如下：")
            for url in page_url_list:
                print(f"第{page_url_list.index(url) + 1}页:{url}")
            for url in page_url_list:
                print(f"\n准备下载第{page_url_list.index(url) + 1}页:{url}")
                # 6-3、每页30张图，根据json结构 通过pic_url()，提取图片信息
                r = requests.get(url)
                page_pic_json = json.loads(r.content)
                # 6-4 遍历一页图片
                for pic_index in range(len(page_pic_json["data"])):
                    # 6-5 遍历用户选择的质量
                    for quality in picture_quality:
                        # 此处直接从json提取数据需要啥拿啥，参考信息网址如下
                        # http://wallpaper.apc.360.cn/index.php?c=WallPaper&a=getAppsByCategory&cid=6&start=0&count=30
                        pic_name = f"{quality}-{page_pic_json['data'][pic_index]['id']}-{(page_pic_json['data'][pic_index]['tag']).replace('_', '')}"
                        pic_name = (
                            (((pic_name.replace('全部 ', '')).replace('category', '')).replace('  ', '_')).replace(' ',
                                                                                                                 '')).replace(
                            '__', '_')
                        pic_url = page_pic_json["data"][pic_index][quality]
                        # 6-6 下载、保存
                        self.download_pic(pic_name, sort_name, pic_url)


class search_wallpaper:
    """
    http://so.picasso.adesk.com/v1/search/vertical/resource/火影?limit=30&channel=default&skip=2
    搜索壁纸，基本壁纸都是竖屏和phone_wallpaper类一个资源api
    """

    def __init__(self):
        self.search_url = "http://so.picasso.adesk.com/v1/search/vertical/resource/{}?limit=30&channel=default&skip={}"
        self.search_str = input("请输入搜索内容:\n")
        if self.search_str == "":
            self.search_str = "美女"

        self.page = input("下载几页？\n默认一页30条结果，具体以下载数量为准，部分搜索结果可能整页。")
        if self.page == "":
            self.page = 1
        else:
            self.page = int(self.page)

        print("请选择图片质量,共有4种质量可供选择：thumb(350*540) < img(720*1290) < wp(原尺寸)")
        self.picture_quality = input("选择多个质量图片请用逗号进行分隔,全选输入大写ALL。\n")
        self.picture_quality = ((self.picture_quality.replace(",", "，")).replace(" ", "")).split("，")
        if self.picture_quality[0] == "":
            self.picture_quality = ["wp"]
        elif self.picture_quality[0] == "ALL":
            self.picture_quality = ["thumb", "img", "wp"]

    @staticmethod
    def r_search(page_url, page):
        """请求并保存一页内容，返回格式化后的py格式对象。入参为请求url和页码"""
        r = requests.get(page_url)
        format_str = json.loads(r.content)
        print(f"第{page + 1}页信息已保存：\n{format_str}")
        return format_str

    def save_format_str(self):
        """把所有分页信息保存在一个字典并返回"""
        pages_list = [str(i * 30) for i in range(int(self.page))]
        pages_url_list = [self.search_url.format(self.search_str, page) for page in pages_list]
        print("所有请求分页地址已生成：")
        for pages_url in pages_url_list:
            print(pages_url)

        all_page_message = list()
        for page_url in pages_url_list:
            format_str = self.r_search(page_url, pages_url_list.index(page_url))
            all_page_message.append(format_str)
        print(f"所有分页信息已保存:{all_page_message}\n\n")
        return all_page_message

    def download_pic(self, pic_name, pic_url):
        """默认下载D:/wallpaper_download/search_wallpaper/{self.search_str}/{pic_name}/.jpg pic_name入参不用传入.jpg"""
        r = requests.get(pic_url)
        file_path = f"D:/wallpaper_download/search_wallpaper/{self.search_str}/{pic_name}.jpg"

        with open(file_path, "wb") as f:
            f.write(r.content)
        print(file_path, "\t\t保存成功")

    def check_folder(self):
        """校验目录，没有则创建。校验3层 D:/wallpaper_download/desktop_wallpaper/{self.search_str}"""
        if not os.path.exists(f"D:/wallpaper_download/search_wallpaper/{self.search_str}"):
            if not os.path.exists("D:/wallpaper_download/search_wallpaper"):
                if not os.path.exists("D:/wallpaper_download"):
                    os.mkdir("D:/wallpaper_download")
                os.mkdir("D:/wallpaper_download/search_wallpaper")
            os.mkdir(f"D:/wallpaper_download/search_wallpaper/{self.search_str}")

    def download_all(self, all_page_message):
        self.check_folder()
        print(f"准备进行下载，本次下载内容共计{self.page}页\n\n")
        for page_message in all_page_message:
            print(f"准备下载第{all_page_message.index(page_message) + 1}页！")

            page_message_one = page_message["res"]["vertical"]
            for pic_messages in page_message_one:
                pic_tag = "_".join(pic_messages["tag"])  # 拼接列表
                pic_id = pic_messages["id"]

                for quality in self.picture_quality:
                    pic_name = quality + "-" + pic_id + "-" + pic_tag
                    self.download_pic(pic_name, pic_messages[quality])
                    # pic_thumb = pic_messages["thumb"]
                    # pic_img = pic_messages["img"]
                    # pic_wp = pic_messages["wp"]
            print(f"第{all_page_message.index(page_message) + 1}页下载完成\n\n")
