#Python / pyinstaller/01_hello_cli
# 소스 파일을 더블클릭 하면 코드를 열어주지 실행이 되지 않음. 
print('Hello python')
#5초간 종료되지 않도록 ...
import time 
time.sleep(5)

# 터미널 / 뉴 터미널 
#terminal / new terminal , pip list ,exit -> 이제 파이썬 실행 파일 만들기 준비끝
# pip install pyinstaller 설치.

# 소스파일의 디렉토리 폴더-> 오른쪽 마우스 클릭 -> open in integrated terminal -> python hello.py 실행 -> ok -> pyinstaller hello.py  명령을 침 
# 생성된 곳의 폴더 dis -> 배포하겠다(여기에 배포파일(실행파일)이 있다),  build : 2진수로 만들었다. 




#pyinstaller hello.py
# CLI에 로그기록 남기기 위해서 cmd창까지 뜸
#pyinstaller --windowed hello.py  # -- 옵션 windowed 윈도우화된 옵션, cmd 띄우지마....
#build 폴더에 라이브러리가 많음 이것을 하나의 파일로 만드는 방법 
#pyinstaller -w --onefile hello.py 로 하면 하나의 파일로 생성됨. -w은 windowed의 약자 -F ( --onefile 의 약어)
#파일은 무조건 저장해라.