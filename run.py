import pytest
import os



if __name__ == '__main__':
    pytest.main(['-vs','./testcase/TestRunner.py', '--alluredir','./report/allure-data','--clean-alluredir'])
    os.system('allure generate ./report/allure-data -o ./report/allure-report --clean')
