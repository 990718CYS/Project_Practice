# # 문자열 길이
# temp_1 = "Life is short"
# print (len(temp_1))
#
# # 문자열 슬라이싱
# temp_2 = "Life is valuable"
# slicing = temp_2[:4]
#
# # 문자 개수 세기
# print(temp_2.count("L"))
#
# # 문자 위치 찾기
# temp_3 = "apple"
# print (temp_3.find("a"))
#
# # 문자열 삽입
# temp_4 = "apple"
# print(",".join(temp_4))
#
# # 소문자,대문자 바꾸기
# temp_5 = "apple"
# temp_6 = "banana"
# print(temp_5.upper(), temp_6.upper())
from ctypes import c_time_t

from numpy.f2py.crackfortran import endifs

# 공백 지우기
# temp_7 = " apple "
# print(temp_7.lstrip())
# print(temp_7.rstrip())
# print(temp_7.strip())

# 문자열 바꾸기
# temp_8 = "Life is good"
# print(temp_8.replace("good","Bad"))

# # 문자열 나누기
# temp_9 = "Life is short, Python is valuable"
# print(temp_9.split(","))

# # list
# a_list = [1,2,3,4,5]
# b_list = ['a','b','c','d','e']
# c = a_list + b_list
# print(c,type(c))
# print(len(c))
# print(a_list[0])
# print(a_list[:3])
# print(a_list[-1])

# 중첩 list
# a_list2 = [1,2,3,[4,5,6]]
# print(a_list2)
# print(a_list2[3])

# # 리스트 삭제/추가
# a_list3 = [1,2,3,4,5]
# del a_list3[3]
# print(len(a_list3))
# a_list3.append('Hello')
# print(a_list3)

# 리스트 정렬
# a_list4 = [1,5,2,3,4]
# a_list4.sort()
# print(a_list4)

# 리스트 요소의 위치 반환
# a_list5 = [1,2,3,4,5]
# print(a_list5.index(3))

# 리스트 요소 삽입
# a_list6 = [1,2,3]
# a_list6.insert(0,10)

# 리스트 요소 제거
# a_list7 = [5,4,3,2,1,5,4,3,2,1,5,4,3,2,1]
# a_list7.remove(5)
# print(a_list7)

# 리스트 요소 뽑기
# a_list8 = [5,4,3,2,1,5,4,3,2,1]
# print(a_list8.pop(1))

# 리스트 요소 개수 세기
# a_list9 = [5,4,3,2,1,5,4,3,2,1]
# print(a_list9.count(1))

# 튜플 자료형
# a_tuple = (1,2,3,4,5)
# b_tuple = ('a','b','c','d','e')
# c_tuple = a_tuple + b_tuple
# print(c_tuple)
# print(type(c_tuple))

# 튜플 인덱싱과 슬라이싱
# print(c_tuple[6])
# print(c_tuple[:4])

# 딕셔너리 자료형
# a_dictionary = {'name': 'Choiyoonsu', 'age':30, 'birthday':[7, 18]}
# print (a_dictionary['name'])
# a_dictionary['apartment'] = 'siheung'
# print (a_dictionary['apartment'])
# b = list(a_dictionary.keys())
# print(b,type(b))
# c = a_dictionary.items()
# print(c,type(c))

# dict 키로 값 호출하기
# a_dictionary = {'name': 'Choiyoonsu', 'age':30, 'birthday':[7, 18]}
# print (a_dictionary.get('name'))
# print (a_dictionary.get('house','No data'))

# 집합 자료형 -> 중복을 제거
# a = {1,2,3,4,5,4,3,2,1,6}
# b = set([1,2,3,4,5,3,2,1,7])
# c = list(b)
# d = tuple(b)
# e = a & b #교집합
# f = a.intersection(b) #교집합
# g = a|b # 합집합
# h = a.union(b) # 합집합
# i = a - b # 차집합
# j = a.difference(b) # 차집합
# print (a,b,type(a),type(b))
# print(c,type(c))
# print(d,type(d))
# print(e,type(e))
# print(f,type(f))
# print(g,type(g))
# print(h,type(h))
# print(i,type(i))

# # 논리 자료형
# a = True
# b = False
# print(a,type(a))

# 파이썬 제어문
# a = True
# if a:
#     print("참")
# else:
#     print("거짓")
# x = 3
# y = 7
# if x > y:
#     print('x는 y보다 크다')
# else:
#     print('x는 y보다 작다')
# if (x > y) | (x < y):
#     print('문제가 있다')
# else:
#     print('같다')
# x = 3
# y = [1,2,3,4,5]
# if x in y:
#     print('x is in y')
# else:
#     print('x is not in y')

# while 문
# a = 0
# while a < 5:
#     print('a의 값은 %s입니다'%a)
#     a += 1
# a = 0
# b = ['사과','바나나','포도']
# while a<len(b):
#     print('바구니에서 %s를 꺼냈습니다'%b[a])
#     a+=1

# for 문
# a = [41,53,64,43,56]
# b = sum(a)/len(a)
# for i in a :
#     if(i<b):
#         print('평균보다 작다')
#     else :
#         print('평균보다 크다')
# for i in range(2,10):
#     print(i)
# for i in range(2,10):
#     for j in range(1,10):
#         print(i*j,end = ' ')
#     print('')

# 파이썬 함수
# a = [5,6,7,8]
# result_insert = []
# result_append = []
# result_extend = []
# for i in a :
#     result_insert.insert(0,i)
#     result_append.append(i)
#     # result_extend.extend(i) -> extend는 iterable : list/set/dictionary만 가능. for문을 돌리는 i는 int형.
# print (result_insert)
# print (result_append)
# # print (result_extend)

# def add(a,b):
#     return a+b
# a=3
# b=7
# print(add(a,b))