import pytest
from utils.excel_utils import read_excel
from jinja2 import Template
from utils.allure_utils import allure_init
from utils.analyse_case import analyse_case
from utils.send_request import send_http_request,send_jdbc_request
from utils.asserts import http_assert,jdbc_assert
from utils.extractor import json_extract,sql_extract


class TestRunner:

    #读数据
    data=read_excel()

    all={}



    @pytest.mark.parametrize('case', data)
    def test_case(self,case):
        all=self.all


        #根据all的值渲染case中的参数，现将字典case强转成字符串形式渲染给all，再讲渲染后的all强转成字典形式赋值给case
        case=eval(Template(str(case)).render(all))


        #初始化allure报告
        allure_init(case)
        
        request_data=analyse_case(case)
  

        res=send_http_request(**request_data)

        #http响应断言
        http_assert(case,res)

        #数据库断言
        jdbc_assert(case)



            #数据提取
            #提取json数据
        json_extract(case,res,all)
            

            #提取sql数据
        sql_extract(case,all)
