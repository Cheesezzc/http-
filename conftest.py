# import pytest
# import pymysql
# from config import *

# @pytest.fixture(scope='session',autouse=True)
# def a():
#     print('初始化')


#     yield


#     #销毁冗余数据
#     sqls=['delete from user',
#          'delete from role',
#          'delete from user_role',
#         ]

#     conn = pymysql.connect(
#                 host=DB_HOST,
#                 port=DB_PORT,
#                 user=DB_USER,
#                 password=DB_PASSWORD,
#                 database=DB_NAME,
#                 charset=DB_CHARSET,
#                 autocommit=True
#             )

#     cursor = conn.cursor()

#     for sql in sqls:
#        cursor.execute(sql)

#     cursor.close()
#     conn.close()