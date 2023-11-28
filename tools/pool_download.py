# -*- coding: UTF-8 -*-
# 2023/11/26 23:30
from concurrent.futures import ThreadPoolExecutor, wait
import requests
from retry import retry

from tools.get_configer import my_configer
from tools.get_logger import my_loger

configer = my_configer()
logger = my_loger()


class thread_pool_download:
    """
    在线程池进行独立下载
    """

    def __init__(self, download_img_list, callback_obj):
        """
        批量下载任务
        :param download_img_list: 待下载图片列表
        :param callback_obj: 所有下载任务完成时回调的方法,方便通知其他线程
        """
        self.download_img_list = download_img_list
        self.run_result = None  # 运行结果
        self.callback_obj = callback_obj
        # TODO:考虑通过yield来实现回调缓存更新.  通过传入g.send来实现后半部分更新
        """
        def generate():
            i = 0
            while i < 5:
                print("我在这。。")
                xx = yield i  # 注意，python程序，碰到=，都是先从右往左执行
                print(xx)
                i += 1
        
        g = generate()
        
        g.send(None)  # <==> next(g) 第一次启动，执行到yield i(此时i=0)，挂起任务，主程序继续往下执行
        
        g.send("lalala")  # 第二次唤醒生成器，从上次的yield i 处继续执行，即往左执行，把lalala赋值给xx后，往下执行，直到下次的yield i(此时i=1)，挂起任务
        
        # next(g)  # <==>g.__next__()不常用
        """
        self.run()

    def run(self):
        with ThreadPoolExecutor(max_workers=10) as download_pool:  # 创建一个最大容纳数量为5的线程池
            for img_info in self.download_img_list:
                url = img_info[0]
                save_path = img_info[1]
                task_future = download_pool.submit(self.download_img, url, save_path)
                setattr(task_future, "url", url)
                setattr(task_future, "save_path", save_path)

                # 给所有task_future添加完成回调任务
                task_future.add_done_callback(self.future_call_back)

            # 等待所有已提交的任务完成后再关闭线程池。
            download_pool.shutdown(wait=True)

        # 任务完成回调
        self.callback_obj()

    def future_call_back(self, task_future):
        try:
            task_future_result = task_future.result()
            if task_future_result:
                pass

        except:
            if not self.run_result:
                self.run_result = False
            task_future_exception = task_future.exception()
            logger.error(f"经过多次尝试,仍有future下载错误,报错信息为:{type(task_future_exception)}-url:{getattr(task_future, 'url')}-save_path:{getattr(task_future, 'save_path')}-raise:{task_future_exception}")

    @retry(tries=5)
    def download_img(self, url: str, save_path: str) -> None:
        """
        根据传入的图片地址,进行下载\
        :param self:
        :param url: 图片url
        :param save_path: 保存路径
        :return:
        """

        r = requests.get(url)
        response = r.content

        with open(save_path, "wb") as f:
            f.write(response)

        r.close()

        logger.info(f"图片:{url}---{save_path}保存成功")
