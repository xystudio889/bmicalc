__version__ = "0.1.0"
__author__ = "bmicalc"

def bmi_calc(height, weight):
    '''计算bmi
    
    :param height: 身高，单位为米
    :param weight: 体重，单位为公斤
    :return: bmi值
    ''' 
    bmi = weight / (height ** 2)
    return bmi