import pandas as pd
# s = pd.Series([1,3,5,6,8])
# print(s)
# v = [[1,2,3],[4,5,6],[7,8,9]]
# i = ['첫째행','2','3']
# c = ['컬럼1','2','3']
#
# df = pd.DataFrame(v,index=i,columns=c)
# print(df)

# d = [
#     ['100','강백호',9.7],
#     ['101','송태섭',8.9],
#     ['102','서태웅',9.3],
#     ['103','채치수',6.1]
# ]

# df = pd.DataFrame(d,columns=['번호','이름','점수'])
# print(df)

# d = {
#     '번호' : ['100','101','102','103'],
#     '이름' : ['강백호','송태섭','서태웅','채치수'],
#     '점수' : [9.7,8.9,9.3,6.1]
#     }
# df = pd.DataFrame(d)
# print(df)

# csv 파일로 생성하기
housing_df = pd.read_csv("./sample_data/california_housing_test.csv")
# print (housing_df.head()) # 앞에서 부터 5개
# print (housing_df.tail()) # 뒤에서 부터 5개
# print(type(housing_df))
# print(housing_df.head(3))
# print(housing_df.shape) # 데이터 행/열 개수
# print(housing_df.info()) # Non-Null Count : Null이 아닌 Data의 개수를 나타냄. -> 머신러닝에서 결측 데이터가 없는 부분을 파악.
# print(housing_df.describe()) # 기술 통계를 보는 함수 -> 숫자값만 파악.