# -*- coding: UTF-8 -*-
# 2023/11/26 23:17


import requests
import configparser
import os
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from PIL.ImageTk import PhotoImage as pil_PhotoImage
import requests

from tkinter import filedialog, BooleanVar
from ttkbootstrap.scrolled import ScrolledFrame
from ttkbootstrap import Button, Checkbutton
