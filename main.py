# -*- coding: UTF-8 -*-
# 2023/11/16 13:14

"""
横屏：
	分类：http://wallpaper.apc.360.cn/index.php?c=WallPaper&a=getAllCategoriesV2&from=360chrome&adult=false&first=1&order=hot
	分类下地址分页获取：http://wallpaper.apc.360.cn/index.php?c=WallPaper&a=getAppsByCategory&cid={取上面分类id}&start={从0起累加壁纸数}&count={获取的本页壁纸总数，默认16}&from=360chrome
	壁纸地址：取上面返回地址data信息中的几个不同img尺寸，其中url是最大的4K



竖屏：
	分类：http://service.picasso.adesk.com/v1/vertical/category?limit=30&skip=30&adult=false&first=1&order=hot
	分类下图片列表：http://service.picasso.adesk.com/v1/vertical/category/{上面分类ID4e4d610cdf714d}/vertical?limit={每页数量}&skip={跳过数量，0起}&adult=false&first=1&url=http://service.picasso.adesk.com/v1/vertical/category/4e4d610cdf714d2966000003/vertical&order=new
	图片地址：   img 1080*1920      preview最大尺寸

	最新：http://service.picasso.adesk.com/v1/vertical/vertical?limit={每页数量,默认16}&skip={跳过数量}&adult=false&first=1&url=http://service.picasso.adesk.com/v1/vertical/vertical&order=new
	搜索：http://so.picasso.adesk.com/v1/search/vertical/resource/{搜索关键词}?limit={每页数量,默认16}&channel=default&skip={跳过数量}&adult=false&first=0&order=new
"""
