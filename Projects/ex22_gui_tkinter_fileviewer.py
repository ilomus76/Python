# tkinter file choice & viewer [ 엑셀 파일을 읽어서.. 내용을 보여주는 GUI]

# 기능 요구사항 PRD product requirement document 가 솔루션 만들때 쓰는 문서 -여기에 기능요구사항이 있음. 

# 기능 요구... 
# AI 에 쓰게 할때도 이런걸 사용함. 
# 질문을 정제할 필요가 있는데 이런 것을 프럼프트 엔지니어라 함.

#1. 파일 선택 버튼을 누르면 엑셀파일을 선택할 수 있어야 함.
#2. 선택한 파일경로는 Entry 요소에 보여줘야 함. 
#3. '파일읽기'버튼을 누르면 해당경로의 엑셀파일을 pandas 로 읽어야 함. -> 꼭 pandas라고 해야함. 이게 없으면 openpyxl로 함. 
#4. '그래프보기'버튼을 누르면 숫자데이터들이 선 그래프로 보여야 함.
#5. '엑셀데이터보기'버튼을 누르면 다시 표형태의 데이터가 보여야 함. 

# 위의 것을 AI에 주면 내가 원하는 형태로 줄 것이다.. 이것이 바이브 코딩의 양식이다... 
# 이 요구사항을 AI 주면 만들어 주지만 우리가 생성형 AI라고 하고 코딩하자..

#0. 필요한 라이브러리 추가
from tkinter import *  # 변수 함수 위젯 만 가져오고 서브모듈 못가져옴.
from tkinter import filedialog, messagebox, ttk # 7-1   , 7-5 , 8-1(추가위젯이 있다고 함.)
#7-4
import os # 파일경로를 제어하는 표준모듈 - 설치없이 그냥 import , os 운영체제의 파일경로 
import pandas as pd  # 엑셀처럼 표형태의 데이터를 쉽게 분석할수있는 기능을 가진 외부모듈 
# 외부모듈은 설치해야 함. 우리는 설치했다. 

# 10-2
# 그래프 표시에 필요한 라이브러리 및 설정.
import matplotlib.pyplot as plt # matplotlib안에 pyplot이 라는 게 있음
# 한글이 깨짐.
plt.rcParams['font.family']='Malgun Gothic' # 매개변수 ,한글 깨지지 않도록...... 
plt.rcParams['axes.unicode_minus']=False # 축 False를 안주면 - 도 깨진다고 함.  # - 기호가 깨지지 않도록...  


#10-6
# 그패프를 tkinter에서 사용하도록 연결해주는 모듈
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg # agg 집계하다에서 나옴. 외우지 마 AI 가 다 해 줌. 
# 매플럽과 툴킷을 연결해줌. 

# 그래프가 그려질 도화지 Tkinter가 인식가능한 도화지가 필요함. 일반 figure는 안됨.
figure_canvas = None


#pandas로 읽은 데이터는 표형태 모습이며.. 이를 DataFrame이라는 타입으로 관리함. 
# 한줄을 시리즈라고 함. 표처첨 생긴것을 DataFrame이라고 함. 이것은 자료형... 엑셀에서 데이타를 가져와 객체로 만들어 주는 것이 DataFrame임. 
# 함수가 파일 읽기 기능이라고 하면 age 라고 10을 설정 , 함수 안 변수는 지역 변수 , 함수간에 사용하려면 함수 밖에 사용해야 함. 전역변수 쓸값 없으면 None. 
# 이 파이썬 파일 어디서든 인식하도록.. 전역변수로 선언(만들기)

data = None # 빈값 .. 어디서든 인식이 됨. 


#1. 최상위 컨테이너 위젯 생성
# 다른 위젯을 담는 것을 컨테이너라 함.

window = Tk()
window.title('엑셀 파일 뷰어')
window.geometry('800x600')

# 영역 3개 , 엔트리 1 버튼 2 -> 이것을 하나의 프레임 , 왼쪽으로 배치 pack 방식으로 
#  두번째 프레임 : 버튼 있는 프레임
# 세번째 프레임 -> tree view , 표 만들때 사용..... 

# 2. 파일 선택 영역 Frame
frame_top = Frame(window) # 사이즈는 내가 다 먹을 거니 안해도 됨. 
frame_top.pack(padx=10,pady=5, fill ='x') # 여백 
# 판넬은 투명해서 실행하면 안보임. 

#3. 파일의 경로를 직접입력하거나.. 선택된 파일의 경로가 보여지는 한줄입력 위젯을 Frame에 붙이기.
entry = Entry(frame_top,width=60) # 대문자 기준으로 60글자 정보 들어갈 사이즈
entry.pack(side = 'left',padx=5) 

#6. 버튼 클릭시 발동할 함수들 만들기(정의하기)
#6-1. 파일선택 버튼 클릭시.
def clicked_file_chooser():
    #7. 파일선택기가 보여지도록 해야함. tkinter(모든 위젯이 있음.) 의 서브모듈(하위폴더라 생각하면됨) filedialog를 import 해야한다. 
    #7-2 
    #file_path=filedialog.askopenfile(title='엑셀 파일 선택기',filetypes=[("엑셀 파일들","*.xlsx *.xls"),("모든 파일","*.*")]) 
    file_path=filedialog.askopenfilename(title='엑셀 파일 선택기',filetypes=[("엑셀 파일들","*.xlsx *.xls"),("모든 파일","*.*")]) 
    # 파일선택기야 파일오픈을 묻는 것을 띄워죠 , 확장자 선택 filetypes  xlsx 신규  
    # 기능의 선택값이 file_path

    #7-3 선택된 파일결로를 entry요소에 쓰기[단, 선택 안했을 수도 있으니...]
    if file_path: # 파이썬은 빈값 None, '' ,0을 제외하고는 모두 참. ( True)
        # 기존에 선택된 경로가 있다면 지우기..... # 기존의 길이가 길면 그 앞에 넣고 그이전값이 밀려간다. 
        entry.delete(0, END) # 0번 위치부터 끝까지 지우기..
        entry.insert(0,file_path) # 0번 위치부터 글씨 쓰기.... 이경우 기존의 글씨는 지워짐..  
        
    #pass  # 구조만 만들고 조금 있다 쓸게.

    #----------------------------------------------------------------------------
#6-2. 파일읽기 버튼 클릭시.
def clicked_file_reader():
    #엑셀파일을 pandas라는 외부모듈을 이용하여 읽어오기 [필요한 모듈을 추가해야함.]
    #7-4 
    #읽어온 데이터를 표형태로 관리하는 DataFrame 객체에 저장
    #전역변수인 data 변수를 사용하겠다고 명시 
    global data # 위에서 선언한 변수를 사용함.
    
    # 사용자가 선택한 엑셀파일 경로를 읽어오기.
    file_path=entry.get() # Entry 요소에 써 있는 글씨 취득... 
    # 지역변수 , 파일선택에 있는 변수에도 있지만 여기에서는 사용못함. 지역변수이기 때무에
    # print(file_path)
    if not os.path.exists(file_path): # 파일을 가져오다 네트워크상에서나 누가 지워 없어질수도 있음.
        # 파일이 없어서..사용자에게 안내문구(messagebox)를 보여주고.. 파일읽기 기능을 더이상 수행하지 않기!!
        # 7-5
        messagebox.showerror('파일읽기 오류','파일을 찾을 수 없습니다.')
        return  # 함수종료... return 으로 None
    data = pd.read_excel(file_path) 
    # 일단, 잘 읽어지는지 확인차.. console창에 출력해보기 
    print(data) # gUI가 아니라 console창에 출력  
    # 우리는 데이타를 GUI에 보여줄것이다. console이 아니라... 

    # 읽은 표형태의 데이터를 GUI로 보여주는 코드 작성... 이게 너무 길것 같아서.... 
    # 별도의 함수영역을 만들어서 호출.
    show_data() # 함수 호출... 이 함수를 만들어야 함.. 
#-----------------------------------------------------------

    # pass  # 구조만 만들고 조금 있다 쓸게.




#4. 파일선택 버튼 [ Entry 요소 옆에 배치]
btn_file_chooser=Button(frame_top,text='파일선택',command=clicked_file_chooser)
btn_file_chooser.pack(side='left',padx=5) # 엔트리와 같은 위치라서 팩 방식이라서 옆에 붙음. 

#5. 선택된 파일 읽기 버튼 [ 파일선택 버튼 옆에 배치]
# 우리에겐 긴예제,, 현업에선 짧은 것.
btn_file_reader = Button(frame_top, text='파일읽기', command=clicked_file_reader)
btn_file_reader.pack(side='left', padx=5) # 왼쪽, 딱 붙는게 싫으니 여백 5정도


# 7-6
# [파일읽기]버튼 클릭시 읽어온 data 를 GUI로 보여주는 코드가 작성된 함수영역

#9
def show_data():
    # 전역변수인 표형태의 데이터를 사용하겠다고 xxxxxx
    global data
    # 보여줄 데이타가 없으면 하지마!!!
    if data is None:   # is 구문 처음봄...  : is None == None 은 같은 의미 
        return 
    # pass



    # 10-8 
    # 그래프를 제거되지 않기에 직접 제거
    global figure_canvas
    if figure_canvas is not None:
        figure_canvas.get_tk_widget().destroy()
        figure_canvas=None 

    # -----------------------End ------------------------------------------ 

    # 기존 표 모양이 있다면 모두 제거!!
    # treeview.delete(headings,1,2,3,4)
    treeview.delete( *treeview.get_children()) # 리스트로 주고 별모양으로 언팩킹 연산자...  트리뷰밑의 모든 자식들의 것을 리스트로 가져와서 언팩킹해서 줘.. 기존에 있는 tree를 제거하기 위한 것.
    # *(언패킹 연산자) 리스트나 튜플 안의 요소를 개별 인자로 풀어줌. 함수명( [ 10,20,30]) # 변수 리스트 하나--> 함수명(10,20,30) # 상수 변수 3개
    #기존의 리스트를 풀어서 다 지워...

    # 새로운 표 모양 만들기..

    # 표의 칸(column)들의 이름을 treeview가 알아야 함. header 부분 ( 헤딩요소, 머리요소)
    # dictionary임
    # treeview 설정 : 표의 칸(column)들의 이름을 trieview가 알아야 함.
    #treeview['columns'] = data.columns # column 이름들...    data의 칸만큼 만들어....
    treeview['columns'] = list(data.columns) # column 이름들...    data의 칸만큼 만들어.... 자료형을 리스트로 변환
    treeview['show'] ='headings' # 이걸 지정하지 않으면 컬룸명이 표시되지 않음. 

    # 여기까지는 칸들만 만든것임. 
    # 

    # 표의 제목줄 (heading)에 컬룸명들 설정해 주기...
    for col in data.columns:
        treeview.heading(col,text=col) # 보여질 글씨
        treeview.column(col, width=120) # 칸 너비 

    
    # 데이터 삽입. 
    for idx , row in data.iterrows():   # 데이타프레임의 갈 줄을 이터레이터로 반복 접근.     # iter : 반복해라... iterrows .반복해 행들을..
        #판다스를 쓰는 모습을 보아라...
        #print(idx, row)  # 리스트와 다르게 세로로 보여주고 있다.. data frame의 출력모습. 
        print(list(row))
        treeview.insert("","end",values=list(row)) # 아무것도 안쓰면 최상위라는 것.
        #"" : 최상위 레벨(parent--treeview)
        #"end" : 마지막 줄에 추가 

# 10
# 그래프 형태로 Treeview에 데이터를 표시하는 기능 함수
#10-1
def show_graph(): # 그래프로 데이타를 보여주는것.
    global data
    if data is None:
        return
    # 기존 표구조들을 모두 제거
    treeview.delete(*treeview.get_children()) # 기존표들 다 제거. 리스트를 언팩킹해서 줘

    # 새로운 그래프 그리기.. 그래프는 matplotlib 외부모듈로 그려낼 수 있음.  ( 모듈을 설치해서 import )
    #10-3
    #1) x축 준비  
    xs=data.iloc[:,0] # x축의 값들. index location : iloc  [:] => 처음부터 끝까지  , 
    # 첫줄~끝줄, 0번칸(첫번째 칸) == 일반적으로 표의 첫번째 칸에 이름들이 존재함... 이게 보통 데이터의 식별자로 활용됨[이름][월별][분기별]
    xs_label = data.columns[0] # 첫번째 칸들의 값이 x 축의 눈금 식별자... 

    #2) y축 값들 준비 [ 단, 그래프는 숫자만 표현이 가능함]
    # 그패서 data 표에서 숫자데이터만 가진 칸들만 추출하기
    numeric_data = data.select_dtypes(include=['int64','float64']) # 자료형 int float str bool

    #3) 그래프 그리기...
    figure= plt.figure(figsize=(10,6)) # 도화지 , pixel이 아니고 칸수도 아니고,,, 어떤 단위라고 함. 10정도, 6정도라고 생각 ,
    # 그래프가 그려질 도화지 준비

    # 데이터의 각 칸마다 선그래프를 그려야 하기에 반복문 만들것이다.  국어, 영어 수학 성적들의 3개의 그래프 여러개의 그래프를 그릴것이다. 
    # 실무에서는 반복문 사용안함.
    for col in numeric_data.columns: # 
        # 각 칸의 첫번째 줄은 컬룸명이어서 그래프에 좌표로 찍지 않음. 
        if col== xs_label:
            continue 
        plt.plot(xs,numeric_data[col],marker='o',label=col) # x축값, y축값 
    
    # 그래프 꾸미기
    plt.xlabel(xs_label)
    plt.ylabel('값들')
    plt.title('엑셀 데이터 그래프')
    plt.legend() # 범례표시 
    plt.grid() # 격자 눈금 라인 표시 

    # 그래프 보여줘!
    #plt.show()

    # 그래프를 tkinter 의 Treeview안에 그려지도록 연결해주는 중간자 역할의 모듈 필요 10_6
    #10_7
    global figure_canvas
    if figure_canvas is None:
        figure_canvas = FigureCanvasTkAgg(figure=figure, master=treeview)
        figure_canvas.get_tk_widget().pack()
    
    # pass

#8. GUI의 나머지 영역 요소들 배치하기.
# 구분선 요소와 표를 보여주는 Treeview요소는 tkinter의 하위모듈(ttk)안에 있음... import 필요.
separator = ttk.Separator(window, orient='horizontal') # 가로 혹은 세로 방향 , 우리는 수평선 
separator.pack(pady=10, fill='x')

# 버튼 2개를 배치하기 위한 Frame 설치 
frame_buttons = Frame(window)
frame_buttons.pack(anchor='center')
# 프레임은 투명

# 버튼 2개를 위 프레임에 붙이기
btn_show_data = Button(frame_buttons,text='엑셀데이터 보기',command=show_data) # 10-1
btn_show_data.pack(side='left',padx=10)

btn_show_graph = Button(frame_buttons,text='그래프 보기', command=show_graph) #10-1
btn_show_graph.pack(side='left',padx=10)


# 그래프 또는 표 형태로 위젯들을 보여주는 Treeview를 나머지 영역 모두 차지하도록 배치 
treeview = ttk.Treeview(window)
treeview.pack(expand=True, fill='both',padx=10, pady=10)
# expand=True, fill='both'를 조합하면 화면을 꽉 채우는 효과 , 여유공간 있으면 다 먹고 다채워. 





#=======================
# 윈도우 보여주고 사용자 이벤트 감지하기...
window.mainloop()