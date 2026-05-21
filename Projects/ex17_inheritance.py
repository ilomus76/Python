#ex17_inheritance.py
#상속 - inheritnace  -- 이미 설계된 다른 클래스를 상속받아 새로운 멤버만 추가하는 문법. 

# 문법보다는 ... 대략적으로 상속을 받는 다는 것을 알아보는 예제. 

#1. 게임 캐릭터 종류 : Robot , FlyRobot , SwimmingRobot 
# robot         : 이동기능, 공격기능
# FlyRobot      : 이동기능, 공격기능, 나는기능 
# SwimmingRobot : 이동기능, 공격기능 , 수영기능

# 캐릭터마다 보유한 기능이 다르기에 각각 class 설계도를 만들어야 함. 
class Robot:
    #__init__(self) # 이것은 안쓰겠다.
    
    #이동기능 
    def move(self):
        print('아장아장..')
    
    #공격기능
    def attack(self):
        print('주먹발사!!')

# 위는 설계 도면 

# 로봇 객체 생성

# 객체 제어를 위해 변수 설정. 그리고 클래스 생성자를 대입
r = Robot() # () 함수를 생성자 함수.. 내부적으로 __init__을 만들어야 하는데 여기서는 안만듬.
r.move()
r.attack()
print()

# 공중유닛 [ Robot + 나는 기능]
class flyRobot(Robot): # 상속 받는 문법 ( 클래스명( 상속받고자 하는 클래스명))
    # 로봇이라면 가져야할 기본기능(이동,공격)을 다시 작성하려니... 짜증 
    # 저 위 Robot class 설계도면에 이미 이동과 공격기능이 있으니...
    # 이를 상속받아 새로운 기능만 추가하면 더 빠르게 설계가 가능.. 

    # 새로운 기능(나는 기능)
    def fly(self):
        print('오~~ 난다~~')

# 공중유닛 로봇 객체 생성
fr = flyRobot() 
fr.move()
fr.attack()
fr.fly()
print()


# 해상유닌 [ Robot + 수영기능]
class SwimmingRobot(Robot):
    # 이미 move(), attack()보유한 상태 
    def swimming(self):
        print('음~파! 음~파')

sr= SwimmingRobot() # 생성
sr.move()
sr.attack()
sr.swimming()
print('-'*30)
print()

############### 상속의 개념 끝 ---  클래스(상속받고자 하는 클래스) ########################

#2. 상속 문법에 대해 조금 더 알아보기 
# First 클래스(parents class) <- 이걸 상속한 Second 클래스 <- 또 이걸 상속한 Third 클래스 (child class)
# 상속받는 것을 차일드 클래스, 상속주는 것을 부모 클래스.
# 클래스 다이어그램의 화살표는 차일드에서 부모로 향하는 화살표로 그림. 

class First:
    # 초기화 함수 ( 생성자 함수)를 만들어 멤버변수 a 만들기 
    def __init__(self): # 내장함수 or magic 함수 ,,
        self.a = 10 
        print('First class가 생성자 constructor!!') 
    
    # 멤버함수 (method) 정의 : 일반함수와 구분 
    def show(self):
        print('a:',self.a)


# f = First() #  이 부분 실행시 __init__ 이 자동으로 호출, 생성됨. show는 실행 안됨. 

# -----------------------------------

# First 클래스를 상속하는 second 클래스 설계해보기.
class Second(First):
    # 이 클래스도 초기화함수(생성자)를 만들어 새로운 멤버변수를 추가할 수 있음.
    def __init__(self):
        # 파이썬언어에서는 자식 클래스의 생성자를 명시적으로 사용할때는 
        # 반드시 부모클래스의 생성자를 명시적으로 호출해야만 상속이 됨. 
        # 상속해주는 클래스를 보통 [부모parent 클래스 or 슈퍼super 클래스 ] 라고 부름.
        # 상속받는 클래스를 보통 [자식 child 클래스 or 서브sub 클래스]라고 부름. 

        # 부모의 생성자를 명시적으로 호출하기!!
        super().__init__() # 부모를 불러서 init 함수를 호출할게.. super() 부모를 뜻함. 
        #가급적이면 부모생성자 호출코드를 첫줄에 작성하는 것을 권장.. ! 
        # print(s.a) 아래의 이 명령은 자식의 INIT이 만들어 구현되는 순간 실행이 안됨. 그래서 super().__init__을 사용해야 함. 
        # 상속되는 것을 보면 부모의  __init__ 이 자식의 __init__에서 같은 함수로 호출이 되니 부모의 __init__ 함수가 자식의 것으로 
        # 대체되는 것으로 보임 ->강사님도 동의하심. 그래서 super().__init__을 사용해서 부모의 것과 자식의 함수를 달리 해야 하는 것 같음. 


        #본인만의 멤버 추가.
        self.b = 20 

        print('Second class constructor!!')
    # 상속받은 First의 show()출력기능함수의 기능을 재정의하여 개선... override 

    def show(self): 
        #print('a:', self.a)  # 이것도 가능하지만 부모의 변수가 많으면 이것은 너무 짜증나는 것이다... 
        # a 변수는 First 클래스의 멤버이며.. 이 값을 출력하는 기능은 
        # 이미 First 부모클래스의 show()로 만들어져 있고... 이를 상속해왔기에...
        super().show() # 부모것은 부모가 출력
        print('b:', self.b) # 내것은 내가 출력 
    #pass 
# Second 객체 생성해 보자.
s = Second()  
# s2 = Second() # 2번째 객체  
 
# 부모를 그대로 가지고 있는 것이다. Second를 만들면 First를 포함하고 거기에 추가하는 느낌이다. 
# 상속은 부모클래스의 멤버만 쪽 뽑아오는 것이 아니라... 자식 객체를 생성할때 그 안에 부모객체로 생성하여 사용하는 문법.
# 마치. 러시안 인형처럼....) 
# .. Second 객체만 생성해도 First 객체의 생성자 함수가 실행되는 것을 확인할 수 있음. 
# 상속을 받으면 부모객체의 멤버를 내것인양 쓸 수 있도록 해주는 것임. 
# 원래라면 s.first라고 해야 하는데 s. 으로 허락해준것임.
print(s.a) # 부모의 멤버를 내것인양  - > 자식의 __init__ 함수가 만들어지게 되면 이 부분이 에러가 생김. 이유는 __init__ 함수가 부모와 자식의 것이 같아 덮어씌워지는 느낌.
print(s.b) # 자식만의 고유 멤버 
print()


# 멤버변수의 값을 직접 출력하는 것 짜증.. 
# 멤버변수의 값을 출력해주는 기능함수를 이용
# 가만보니.. 상속받은 First 클래스에 show()라는 출력기능함수가 존재함. 
#s.show()
# 위 기능은 a 변수만 출력해줌...
# 즉 , 상속받은 기능함수가 있지만... 그 기능함수의 동작이 맘에 안들 수도 있음. 
# 상속받은 기능함수가 맘에 들지 않을때 이를 재정의하여 기능을 개선하도록 함.
# 이를 함수의 오버라이딩 override 라고 부름.  덮어씌워 기존의 것을 없애는 것이 아니라 기존의 것에 올라타는 것임.
# 그래서 밖에서 보면 하나로 보이는 것임.

# 위에서 show를 재정희하고 와서
# 재정의를 하면...
s.show() # 재정의된 second의 show()가 발동함. 


# Second를 상속하는 Third 클래스 만들어 보기... [ 부모 - 자식 - 손주] or [ 조부모-부모-자식]
class Third(Second):
    def __init__(self):
        super().__init__() # second를 가리킴
        print('Thrid class consturctor!!')
        self.c = 30
#-------------------------------

t= Third() 
print(t.a,t.b,t.c)
# 왜 애러 나는지 확인

#====================

# [상속 마무리 예제]
# 어떤 대학앱의 회원데이터 저장 [ 회원종류 여러개]
# 일반회원 : 이름, 나이.
# 확   생 : 이름, 나이, 전공 
# 교   수 : 이름, 나이, 연구과제    # 상아탑
# 근로학생 : 이름, 나이, 전공, 업무 


#1] 일반회원
class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age   # 생성할 대 값을 받자.
        print('Person 객체 생성')

    def show(self):
        print('이름:',self.name)
        print('나이:',self.age)
#--------------------------------------

p = Person('sam',20) 
p.show() 
print()


# 2] 학생 회원
class Student(Person): 
    # 객체 지향의 특징은 부모는 부모가 내건 내가 한다임. 
    def __init__(self,name,age,major):
        super().__init__(name,age)  # 부모의 멤버은 부모가 초기화
        self.major = major   # 내건 내가
        print('Student 객체 생성')
    # 상속받은 show()는 [이름,나이]만 출력함. 그래서 기능 개선 oeverride 재정의 
    def show(self):
        # super() 는 부모를 뜻함. 
        super().show() # 부모의 값들은 부모의 출력기능으로...
        print('전공:',self.major)
#--------------------------------------------------
stu = Student('Robin',23,'ai web') # 객체 생성
stu.show() # 
print()

#3] 교수회원 
class Professor(Person):
    def __init__(self, name, age, subject):
        super().__init__(name,age)
        self.subject = subject 
        print('Professor 객체 생성')
    
    def show(self):
        super().show() # 부모건 부모가
        print('연구과제:',self.subject) # 내건 내가

pro = Professor('park',45, 'ai data analysis')
pro.show()
print()


#4] 근로학생
class AlbaStudent(Student):
    def __init__(self, name, age, major, task):
        super().__init__(name,age, major)
        self.task = task
        print('AlbaStudent 객체 생성')

    def show(self):
        super().show()
        print('업무:',self.task)
alba = AlbaStudent('hong',25,'data','pc management')
alba.show()
print()
#-------------------------------------------------------------------------------
# 모든 책의 내용 끝 !!! 500 page 까지 다 함 불과 11일만에...
# 내용은 여기까지 끝.... 

