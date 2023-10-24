# coding = utf-8
# File basic information: HI —> 2021/10/10 12:50 —> PyCharm
# File: My-Notes -> wallpaper_main.py
from wallpaper_tools import phone_wallpaper
from wallpaper_tools import desktop_wallpaper
from wallpaper_tools import search_wallpaper


class DownWallpaper:
    def __init__(self):
        print("本程序壁纸最终下载路径为D:/wallpaper_download\tso，你的电脑没D盘就别玩了。")
        self.type = input("请选择：下载桌面壁纸输入1，手机壁纸输入2，自定义搜索手机壁纸输入3\n")
        if self.type == "":
            self.type = "1"

    @staticmethod
    def run_desktopWallpaper():
        desktop_r = desktop_wallpaper()
        # 1、根据url请求所有分类，得到json.loads(所有分类原始信息)
        sort_dict = desktop_r.r_All_sort()
        # 2、处理得到的原始json字典，保留id/name,得到一个包含{name:id, name:id}的字典，共18个作为分类字典。
        sort_message_dict = desktop_r.sort_IdName(sort_dict)
        # 3、打印所有分类，询问用户，需要下载分类、下载页数、下载尺寸信息
        desktop_r.show_sort(sort_message_dict)
        # 4、处理询问信息设置默认值（默认随机选一个分类，多个分类以列表返回、默认下载3页、尺寸信息）
        download_sort, picture_quality, download_Pages = desktop_r.ask_user(sort_message_dict)
        # 5-1、准备下载方法，下载方法传入文件名、分类名称图片url只负责下载。
        """desktop_r.download_pic(pic_name, sort_name, pic_url)"""
        # 5-2、准备处理一页图片信息函数，返回所有关键信息包括图片地址唯一id等
        """pic_url(page_pic_json)"""
        # 5-3、准备下载目录校验方法，目前默认目录为"D:wallpaper_download/desktop_wallpaper/{sort_name}",分别检查两层目录无则创建,默认传入类名sort_name
        """desktop_r.check_folder(sort_name)"""
        # 6、准备下载
        # 6-1、遍历所选分类1   ，判断"D:wallpaper_download/desktop_wallpaper/{sort_name}"
        # 6-2、根据所选页码批量生成不同页url,遍历url
        # 6-3、每页30张图，根据json结构 通过pic_url()，提取图片信息
        # 6-4 遍历提取出来的图片信息
        # 6-5 遍历用户选择的质量
        # 6-6 下载、保存
        desktop_r.count_download(download_sort, picture_quality, download_Pages, sort_message_dict)

    @staticmethod
    def run_mobileWallpaper():
        # 1、根据分类请求拿到所有分类字典class_all_dict
        phone_r = phone_wallpaper()
        json_str = phone_r.r_all_class()
        # 2、处理总分类字典，返回包含ename/rname/name/cover/id等信息字典、键为分类rename值、值为其余信息
        sort_dict = phone_r.extract_sort(json_str)
        # 3-1 准备下载方法、目录校验方法、类名打印方法
        # 3-2 打印分类供后面使用
        # phone_r.show_claaa(sort_dict)
        # 3、询问用户需要下载分类列表、下载数据页数max_index、下载图片质量
        download_sort_name, max_page, download_quality = phone_r.ask_user(sort_dict)
        # 4、遍历下载分类
#             根据下载页数，生成下载页码，生成下载页
#             遍历下载下载页
#                 遍历下载质量
#                 提取下载信息
#                 调用下载方法,下载保存
        phone_r.run_downloads(download_sort_name, max_page, download_quality, sort_dict)

    @staticmethod
    def run_search_wallpaper():
        # 1、初始化，询问用户需要下载页数、下载质量、搜索关键词
        search_r = search_wallpaper()
        # 2、请求搜索结果，并把每页结果放在一个列表
        all_page_message = search_r.save_format_str()
        # 3、遍历进行系在
        search_r.download_all(all_page_message)


if __name__ == '__main__':
    case = DownWallpaper()
    if case.type == "1":
        case.run_desktopWallpaper()
    elif case.type == "2":
        case.run_mobileWallpaper()
    elif case.type == "3":
        case.run_search_wallpaper()
    else:
        print("输入错误，请重新输入")
