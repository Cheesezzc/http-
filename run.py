import pytest
import os



if __name__ == '__main__':
    pytest.main(['-vs',r'testcases\TestRunner.py', '--alluredir','./report/allure-data','--clean-alluredir'])
    os.system('allure generate ./report/allure-data -o ./report/allure-report --clean')
    os.system('allure open ./report/allure-report')
