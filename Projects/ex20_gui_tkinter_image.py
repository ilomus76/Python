# image widget 


# ####### 가장 기본. 여기에 넣어라.. ################
# from tkinter import * # 하위모듈 빼고 다 가져와.

# window = tK()
# #사이즈 지정이 없으면 안에 내용물을 감쌀만큼의 사이즈로 자동 조절됨.. 
# window.mainloop() 
# ################################################

####### 가장 기본. 여기에 넣어라.. ################
from tkinter import * # 하위모듈 빼고 다 가져와.

window = Tk()
#사이즈 지정이 없으면 안에 내용물을 감쌀만큼의 사이즈로 자동 조절됨.. 


# 이미지파일을 불러와서 tkinter에서 사용. [ .jpg는 tkinter 가 불러오지 못함.]
img = PhotoImage(file='Projects/images/ms18.png').subsample(2) # 이미지를 서브샘플링.
# 이것은 위젯이 아님.. 이미지 상자 없음..
# 위 이미지를 보여주는 widget 
# 위 이미지를 보여주는 전용 widget은 없음.. 대신 글씨를 보여주던 액자.. label 이용
label = Label(window,image=img) # 라벨이라는 액자에 사진을 넣었다..
label.pack() 

# jpg를 보여주고 싶다면.. 외부 모듈이 추가로 필요함.
# 아이썬의 이미지작업에 특화된 라이브러리 pillow(python image library)
# 외부모듈를 설치필요 ( pip )
# pip install pillow , exit


# 사용 PIL : python image library 
from PIL import Image,ImageTk # tkinter 에서 pillow의 이미지를 인식하도록... 대충 변환해주는 변압기.번환기 같은 것이다.

# PIL 라이브러리로 이미지 불러오기 [ jpg 파일도 가능]
pil_image = Image.open("Projects/images/newyork.jpg")
# 사이즈 조정
pil_image = pil_image.resize((200,250),Image.LANCZOS) # 튜플 , 사이즈를 튜플로.. , 품질옵션.
# pillow image 를 tkinter용 image 로 변환 
img2 = ImageTk.PhotoImage(image=pil_image)

# 이미지 액자에 사진 보여주기. 
label2= Label(window,image=img2)
label2.pack() 

# 버튼 클릭할때 이미지 변경해보기..
# 변경될 이미지를 미리 준비하기
pil_image = Image.open('Projects/images/ms19.png')
pil_image = pil_image.resize((300,250),Image.LANCZOS)

img3 = ImageTk.PhotoImage(image=pil_image)


def eee():
    # label2.config(image=img3)
    img = label2.cget('image') # image 속성값 취득 cget : configure get
    if img == str(img2):
        label2.configure(image=img3)
    else:
        label2.configure(image=img2)

btn= Button(text='change image', command=eee) # window 안써도 됨 
btn.pack()

window.mainloop() 
################################################