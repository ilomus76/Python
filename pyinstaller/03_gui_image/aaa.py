# from tkinter import *
# window =Tk()

# img=PhotoImage(file='resources/image/ms19.png').subsample(2) # 두칸당 하나씩 사이즈 줄임. 
# # 사진 준비됨.
# # 액자 준비 : 라벨
# label = Label(window,image=img)
# label.pack()

# window.mainloop()

# python aaa.py # 파이썬 실행하는 명령... Python/ 디렉토리까지 가지말고... 
# pyinstaller -w -F aaa.py   # -F 은 oneFile의 옵션 의 줄임말

# 여기까지 하면 실행 파일은 만들지만 에러남. 
# 이유는 정말 짜증나게 pyinstaller 로 실행 프로그램 만들때.. 미디어 파일들이 있는 폴더 위치가 
# pyinstaller 만의 특별한 임시폴더로 옮겨져서 만들어짐.
# 그렇기에.. 폴더 경로에 문제가 생김 
# 우리가 보이기엔 리소스 파일의 경로가 맞는데 문제가 생김.

# 그 폴더의 위치가 정해진것이 아니어서... 이 폴더들의 위치를 가지고 있는 
# 특별한 변수명을 활용해야 함. 

# pyinstaller 가 미디어파일을 저장할 위치를 지정한 경로를 찾는 함수 만들기.
import sys  # system
import os

def get_path(user_path):
    try:
        base_path=sys._MEIPASS # pyinstaller라고 만들때 이름이 맥밀런 익스프레스 인스털러라고 했었다고 함. #MEI : pyinstaller의 원래 이름.. McMillan Enterprise Installer
        # 내가 만든 리소스를 저 경로에 넣는다고 함. 
    except:
        base_path= os.path.abspath('.') # absolut path # 현재 위치.. 절대 경로.

    return os.path.join(base_path,user_path)


from tkinter import *

window =Tk()

# img=PhotoImage(file='resources/image/ms19.png').subsample(2) # 두칸당 하나씩 사이즈 줄임. 
img=PhotoImage(file=get_path('resources/image/ms19.png')).subsample(2) # 두칸당 하나씩 사이즈 줄임. 
# 사진 준비됨.
# 액자 준비 : 라벨
label = Label(window,image=img)
label.pack()

window.mainloop()




# 해당 폴더를 오른쪽 클릭하고 open in integrated terminal 을 해서 terminal 창을 띄우고 python aaa.py를 해서 실행되는지 보고 
# 그 다음 아래의 코드를 쳐라. 
# 데이타 추가하겠다. 내 파일이 resources라는 폴더인데 너가쓰는 폴더도 resources라고 해라. 
# #pyinstaller -w -F --add-data "resources;resources" aaa.py 

