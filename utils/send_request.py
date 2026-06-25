import requests
import allure
import pymysql
from config import *


@allure.step('发送http请求')
def send_http_request(**request_data):
    res=requests.request(**request_data)
    return res

@allure.step('发送jdbc请求')
def send_jdbc_request(sql):
    conn = pymysql.connect(
                host=DB_HOST,
                port=DB_PORT,
                user=DB_USER,
                password=DB_PASSWORD,
                database=DB_NAME,
                charset=DB_CHARSET
            )

    cursor = conn.cursor()

    cursor.execute(sql)
    result=cursor.fetchone()
    cursor.close()
    conn.close()
    return result[0]