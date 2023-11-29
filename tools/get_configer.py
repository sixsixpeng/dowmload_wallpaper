# -*- coding: UTF-8 -*-
# 2023/11/26 23:27
import configparser
import os


class my_configer:
    def __init__(self):
        self.set_init_config()

    def set_init_config(self):
        """
        设置默认配置
        """
        self.configer = configparser.ConfigParser()

        if not os.path.isfile("../config.ini"):
            self.configer.add_section("main")
            self.configer.add_section("computer")
            self.configer.add_section("phone")

            # 设置默认值
            self.configer.set("main", "style", "cyborg")

            self.save_config()

        else:
            self.configer.read("../config.ini")

    @property
    def get_sections(self):
        """
        获取所有sections
        :return:
        """
        return self.configer.sections()

    def add_section(self, section):
        """
        给配置添加指定section
        """
        self.configer.add_section(section)

    def get_options(self, section):
        """
        获取指定section的所有选项列表
        """
        return self.configer.get_options(section)

    def has_section(self, section):
        """
        获取是否包含指定的section
        """
        return self.configer.has_section(section)

    def set_config(self, section, option, value):
        """
        在指定section下的option设置值
        """
        if not self.has_section(section):
            self.add_section(section)

        self.configer.set(section, option, value)
        self.save_config()

    def add_main_config(self, option, value):
        self.set_config("main", option, value)

    def add_computer_config(self, option, value):
        self.set_config("computer", option, value)

    def add_phone_config(self, option, value):
        self.set_config("phone", option, value)

    def get_section_configs(self, section):
        """
        返回给定section中每个选项的(name,value)对的列表。
        """
        self.configer.items(section)

    def get_config(self, section, option):
        """
        获取指定section下的option对应值
        """
        self.configer.get(section, option)

    def remove_option(self, section, option):
        """
        从指定的部分中删除指定的选项
        如果该部分不存在，抛出NoSectionError。如果存在的选项被删除，返回True;否则返回False
        """
        self.configer.remove_option(section, option)

    def remove_section(self, section):
        """
        从配置中删除指定的section
        如果这个部分确实存在，返回True。否则返回False
        """
        self.configer.remove_section(section)

    def save_config(self):
        """
        把配置写入文件
        """
        # 将修改后的配置数据写回到文件中
        with open("../config.ini", "w") as configfile:
            self.configer.write(configfile)


if __name__ == '__main__':
    my_configer()
