# 언더바 , 언더스코어 쓰는 5가지 특징 알아보겠다.
# [별외수업] 파이썬에서 사용하는 _(언더스코어)의 다양한 의미!!

#0. 스네이크 표기법의 단어 연결 
#projecttile -> project_title 
project_title = '영화 추천 서비스'

#1. 파이썬 인터렉티브 쉘에서 _는 이전 쉘의 리터럴 값 출력을 다시 요청할때 사용 
# 제목 검색에서 python 을 쳐서 파이션 64 인턱렉티브 쉘을 띄우고 100을 치고 _ 를 치면 100의 값이 출력 
# 

#2. for 문을 사용할때 value 변수를 특별히 사용하지 않을 때 사용... 
for v in range(3):
    print('hello')
print()

for _ in range(3):  # v 를 안쓰니 _로 아무거나라고 표시하는 것임. 
    print('hello')
print()


#3. 리스트 , 튜플의 요소를 분해하여 변수들에 대입해야 할때... 중간에 필요없는 값이 있을 때
aaa = ('sam',20,'seoul')
# print(aaa[0],aaa[2])
# name , address == aaa # 요소긔 갯수와 변수의 갯수가 맞지 않음. 

name , _, address = aaa  # 요소를 받아올때 받아오고 싶지 않은 변수를 설정할때... 
print(name,address)

#4. 숫자 데이터를 표기할때... 자리수 구분을 용이하게.....
print(100000000) # 바로 읽어지지 않아..
print(1_000_000) # 권장 . 자릿수 맞추는 것이 권장. 
# 무조건 3자리일 필요는 없음. 
print(1_00_00)
print(1_00000000_000_00)

#5. 언더바의 위치와 갯수에 따른 네이밍 관습(convention)
# 이름 짓는 관습
#5.1 뒤에 하나의 언더바 variable_  : 파이썬에 이미 예약된 키워드, 표준함수, 모듈과 같은 이읆의 변수명 사용에 대한 문제를 해결할때 사용
#max = max(10,20,30,40,50)  # 이름이 같으면 덮어쓰기 때문에 이 명령은 에러
max_ = max(10,20,30,40,50) 

for_=[ n for n in range(3)]
print(for_)
print()


#5.2 앞에 하나의 언더바 _variable : 모듈이나 클래스 내부에서는 사용하는 변수/함수 -- 모듈 추가할때 import * 할때 제외
#from modules.mymodule import title, _message
from modules.mymodule import *
print(title)
#print(_message) # 에러 ... *로 전부 임포트 했지만 _로 인해 가져오지 못했기 때문.

#5.3 앞뒤에 두개의 언더바 __variable__ : 내장변수 또는 매직 메소드 혹은 dunder(double under) 메소드 -- 파이썬에서 역할 정해놓은 특별한 식별자들
#5.3 앞뒤에 두개의 언더바 __variable__ 내장변수 도는 매직 메소드 혹은 dunder(double under) 메소드 -- 파이썬에서 역할 정해놓은 특별한 
print(__name__) # 직접 실행 : '__main__' ..... import 로 실행되면 '모듈명'

class Person:
    def __init__(self):
        print('초기화 함수 (생성자)')


#.5.4 앞에만 2개 언더바.. 클래스의 멤버를 외부에서 .연산자로 접근 불가능하게 ... private 변수라고 부름. 
class Member: 
    def __init__(self):
        self.name = 'sam'
        self.age = 20 
        self.__address = 'seoul'
    def show(self):
        print(self.name, self.age, self.__address) # 클래스의 멤버에서는 사용 가능. 

m = Member()
print(m.name)
print(m.age)
#print(m.__address) # error 외부에서 .으로 접근 금지함. 실수로 건드릴 까지..

m.show() 
# 멤버 변수를 실수로 잘못 건드릴까봐... 보호하는 목적...
# 미리 정의해놓은 기능함수를 통해서만 사용이 가능하도록.....



# 카멜 표기법 , 스네이크 표기법...파스칼 표기법...


