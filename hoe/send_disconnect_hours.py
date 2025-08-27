from html.parser import HTMLParser
import requests


class HourParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_table = False
        self.in_row = False
        self.in_cell = False
        self.current_data = {}
        self.data_list = []
        self.current_column = 0

    def handle_starttag(self, tag, attrs):
        if tag == 'table':
            for attr in attrs:
                if attr == ('class', 'table-post-list table-shutdowns'):
                    self.in_table = True
        elif tag == 'tr' and self.in_table:
            self.in_row = True
            self.current_data = {}
            self.current_column = 0
        elif tag == 'td' and self.in_row:
            self.in_cell = True

    def handle_endtag(self, tag):
        if tag == 'table' and self.in_table:
            self.in_table = False
        elif tag == 'tr' and self.in_row:
            self.in_row = False
            if self.current_data:
                self.data_list.append(self.current_data)
        elif tag == 'td' and self.in_cell:
            self.in_cell = False
            self.current_column += 1

    def handle_data(self, data):
        if self.in_cell:
            column_mapping = {
                0: 'Вид робіт',
                1: 'Тип відключення',
                3: 'Початок',
                4: 'Кінець'
            }
            if self.current_column in column_mapping:
                column_name = column_mapping[self.current_column]
                self.current_data[column_name] = data.strip()

    def get_page_html(self):
        url = 'https://hoe.com.ua/shutdown-events'
        headers = {'x-requested-with': 'XMLHttpRequest'}
        data = {
            'streetId': '281118',
            'house': '40',
        }

        response = requests.post(url, headers=headers, data=data)
        return response.text

    def final(self):
        html_content = self.get_page_html()
        self.feed(html_content)
        if self.data_list:
            lst = self.data_list[0]
            result_str = ''
            for key, value in lst.items():
                result_str += f'{key}: {value}\n'
            return result_str
        return 'Відключення відсутнє'



