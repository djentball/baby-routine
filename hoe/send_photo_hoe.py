from html.parser import HTMLParser
import re
import requests


TELEGRAM_TOKEN = '5255176696:AAFMKYN9vEodLcEdj-uyoGQXH41H_POORRQ'
HEALTH_CHECK_CHAT_ID = -1001956653684


class ImageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = []

    def handle_starttag(self, tag, attrs):
        if tag == 'img':
            src = dict(attrs).get('src', '')
            if re.match(r'^/Content/Uploads.*\.png$', src):
                self.images.append(src)

    def get_images(self):
        main_url = 'https://hoe.com.ua'
        html_code = requests.get(f'{main_url}/page/pogodinni-vidkljuchennja').text
        self.feed(html_code)
        images = []

        for img_src in self.images:
            images.append(f'{main_url}{img_src}')
        print(images)
        return images




