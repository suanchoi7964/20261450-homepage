#python 3.10 이상 / VS Code에서 실행/ tkinter는 파이썬에 기본 포함(pip 설치 불필요)--파이썬 버전과 tkinter 실행 여부
import tkinter as tk #GUI를 만들기 위해 tkinter를 tk라는 이름으러 불러옴
from tkinter import messagebox #경고장과 안내창을 사용하기 위해 messagebox를 불러옴

MAX_TASKS = 10    #등록할 수 있는 최대 할 일 갯수를 10개로 제한한다.
MAX_LENGTH = 20   #할일의 최대 글자 수를 20자로 제한한다.
tasks = []   # 할일의 내용을 저장할 빈 리스트를 생성한다.
done = []    #할 일의 완료 여부를 저장할 빈 리스트를 생성한다.

def clean_text(text):   #입력 문자열을 정리하는 clean_text함수를 정의한다.
    return text.strip()   #문자열 앞뒤의 공백을 제거하여 반환한다.

def add_task():   #할 일을 추가하는 ass_tast 함수를 추가한다.
    text = clean_text(entry.get())  #입력창의 내용을 가져와 공백을 제거한다.
    if text == "":  #만약 입력한 내용이 비어 있다면을 쓰는 if함수를 사용한다.
        messagebox.showwarning("경고", "할 일을 입력하세요.")  #내용을 입력하라는 경고창 "할 일을 입력하세요"를 띄운다.
        return   #빈 내용이 더 이상 추가도지 않도록 함수를 종료한다.
    if len(tasks) > MAX_LENGTH:  #if문을 써서 입력한 글자 수가 최대 길이를 초과하는지 확인한다.
        messagebox.showinfo("알림", f"할 일은 {MAX_LENGTH}자 이내로 입력하세요.") # 넘는다면 "20자 이내로 입력하세요"라는 안내창을 띄운다.
        return
    if len(tasks) >= MAX_TASKS:  #if문을 써서 할 일의 개수가 최대 개수에 도달했는지 확인한다.
        messagebox.showinfo("알림", f"할 일은 최대 {MAX_TASKS}개까지 가능합니다.") # "최대 할 일은 10개까지 가능하다"는 안내창을 띄운다.
        return  # 최대 개수 초과를 방지하기 위해 함수를 종료한다.
    if text in tasks:
        messagebox.showinfo("알림", "이미 같은 할 일이 있습니다.")  #중복된 할 일이 있다는 안내창을 띄운다.
        return  #중복 등록을 방지하기 위해 함수를 종료한다.
    tasks.append(text)  # 입력한 일들을 tasts리스트에 추가한다.
    done.append(False)  #새로운 할 일의 상태를 미완료로 저장한다.
    entry.delete(0, tk.END) #다음 할 일을 입력 할 수 있도로 입력창을 제거하는 delete함수를 사용한다.
    refresh_list() # 변경된 할 일의 목로고가 상태를 갱신한다.

def toggle_done():  #완료 여부를 연경하는 toggle_done함수를 사용한다.
    selected =  listbox.curselection()  #목록에서 선택한 항목의 인덱스를 가져온다.
    if not selected:  #선택된 함수가 없는지 확인한다.
        messagebox.showwarning("경고", "완료할 항목을 선택하세요.")   #완료할 항목을 선택하라는 경고창을 띄운다.
        return  #선택된 항목이 없으므로 함수를 종료한다.
    index = selected[0]  #첫번째로 선택된 항목의 인덱스를 저장한다.
    done[index] = not done [index]  # 완료 상태와 미완료 상태를 서로 반전시킨다.
    refresh_list() #변경된 완료 상태를 화면에 변경하는 refresh_list를 사용한다.

def delete_task():  #선택된 할 일을 삭제한 delete_tast 함수를 정의한다.
    selected = listbox.curselection() #선택한 항목의 인덱스를 가져온다.
    if not selected:  #선택된 항목이 없는지 확인한다.
        messagebox.showwarning("경고", "삭제할 항목을 선택하세요.")  #messagebox를 통해 "삭제할 항목을 선택하세요."라는 경고창을 띄운다.
        return # 선택된 함수가 없으므로 종료한다
    index = selected[0] #첫번째로 선택된 항목의 인덱스를 저장한다.
    del tasks[index]  #tasks 리스트에서 선택한 할 일을 삭제한다.
    del done[index]  #선택한 할 일을 삭제 했던 할일의 완료 상태를 삭제한다.
    refresh_list()  #삭제된 내용을 화면에 반영한다.

def clear_done():  #완료된 할 일을 모두 삭제하는 clear_done 함수를 생성한다.
    i = len(tasks) -1 #리스트의 마지막 항목 인덱스를 구한다.
    while i >= 0:  #첫번째 항목까지 역순으로 반복한다.
        if done[i]:  #해당 항목이 완료 상태인지 확인한다.
            del tasks[i] #완료된 할 일을  tasks 리스트에서 삭제한다.
            del done[i] # 해당 할 일의 완료상태로 함께 삭제한다.
        i -= 1  # 이전 항목을 확인하기 위해 인덱스를 1 감소시킨다.
        refresh_list() #아까 방금 전 삭제가 끝난 목록과 상태를 refresh함수를 통해 갱신한다.

def count_done():  #완료된 할 일의 개수르 구하는 count_done 함수를 정의한다.
    return done.count(True) #True의 개수를 세어 완료 항목 수를 반환한다.

def count_pending(): #미완료 항목의 개수를 구하는 count_pending함수를 정의한다.
    return len(tasks) -  count_done() #전체 개수에서 완료 개수를 빼서 반환한다.

def refresh_list(): #할 일의 목록과 상태를 갱신하는 refresh_list 함수를 정의한다.
    listbox.delete(0, tk.END) #목록을 새로ㅓ 표시하기 위해 기존 회원 목록을 비운다.
    done_count = count_done() #완료된 할 일의 개수를 구하여 저장한다.
    for i , task in enumerate(tasks): #할 일의 인덱스와 내용을 순서대로 가져온다.
        mark = "[v]" if done[i] else "[]" #mark는 V로 표시되고 완료표시는 [v] 미완료 표시는 []로 한다.
        listbox.insert(tk.END, f"{mark} {task}")  #완료 표시와 할 일 내용을 목록 끝에 추가한다.
    rate = done_count / len(tasks) * 100 if tasks else 0  #달성률을 백분율로 계산하여 구하고 할 일이 업승면 0으로 생성한다.
    status.config(text = f"전체 {len(tasks)}개 / 완료 {done_count}개 / 미완료 {count_pending()}개/ 달성률{rate : .0f}%")
    #전체 완료 미완료 개수와 달성률을 정수 형태의 백분율로 표시한다.
root = tk.Tk()
root.title("할 일 관리 프로그램")
root.geometry("380x440")

title_label = tk.Label(root, text = "할 일 목록", font= ("맑은 고딕", 14, " bold"))  #할 일 목록이라는 제목을 맑은 고딕 14포인트 굵은 글씨로 생성한다.
title_label.pack(pady=8)  #제목을 화면에 배치하고 위아래 여백을 8로 설정한다.

entry = tk.Entry(root, width = 30, font = ("맑은 고딕" , 11))  #너비 30, 글자 크기 11인 할 일 입력창을 생성한다.
entry.pack(pady = 4)  #입력창을 배치하고 위아래 여백을 새로 설정한다.
entry.bind("<Return>", lambda event: add_task())  #엔터키를 누르면 add_task함수가 실행되도록 연결한다.

button_frame = tk.Frame(root) #여러 버튼을 묶어서 배치하기 위한 프레임을 생성한다.
button_frame.pack(pady = 4) #버튼 프레임을 배치하고 위아래 여백을 새로 설정한다.
tk.Button(button_frame, text = "추가", width = 8, command= add_task).grid(row= 0, column = 0, padx = 3) #추가 버튼을 생성하고 연결하여 첫 번째 칸에 배치한다
tk.Button(button_frame, text = "삭제", width = 8, command= delete_task).grid(row= 0, column = 2, padx = 3)
tk.Button(button_frame, text = "완료 표시", width = 8, command= toggle_done).grid(row= 0, column = 1, padx = 3) #완료 표시 버튼을 생성하고 연결하여 두번째 칸에 배치한다.
tk.Button(button_frame, text = "완료 항목 지우기", width = 18, command= clear_done).grid(row= 1, column = 0, columnspan=3,padx = 4)  #삭제 버튼을 생성하고 연결하여 세번째 칸에 배치한다.

listbox = tk.Listbox(root, width = 40, height = 12, font = ("맑은 고딕", 11)) #전체 개수와 달성률 등을 빈 라벨로 만들고 맑은 고딕 10으로 설정한다.
listbox.pack(pady=6)

status = tk.Label(root, text ="" , font = ( "맑은 고딕", 10))
status.pack(pady=4) #상태 라벨을 배치하고 위아래 여백을 새로 설정한다.

refresh_list()  #프로그램 시작시 초기 목록과 상태를 화면에 표시한다.
root.mainloop() #차이 닫힐때까지 프로그램을 유지하고 사용자 이벤트를 처리한다.