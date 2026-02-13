from webbrowser import open as openurl
from tkinter import Tk,Entry,Button,ttk,Text,Label

play_url_list = ['无','原地址播放']

def open_play_url_text():
    with open('play-url') as f:
        for line in f:
            play_url_list.append(line.strip())
        print(play_url_list)

def play_video():
    try:
        if play_url == '原地址播放':
            openurl(entry_video_url.get())
        else:
            video_url = entry_video_url.get()
            link = play_url + video_url
            openurl(link)
        text_insert(f'播放:{entry_video_url.get()}成功，请检查浏览器是否已跳转')
    except:
        text_insert(f'播放:{entry_video_url.get()}失败，请检查是否已选择解析器')

def clear():
    entry_video_url.delete("0","end") 

def text_insert(text_):
    text.insert('insert',text_ +"\n")

def func(event):
    global play_url
    play_url = cbox.get()

open_play_url_text()

root = Tk()
root.title('视频解析')
root.geometry('1000x500')


l1 = Label(root,text="解析选择:")
l1.place(relx=0.02,rely=0.08,relheight=0.08,relwidth=0.06)
cbox = ttk.Combobox(root)
cbox.place(relx=0.08,rely=0.08,relheight=0.08,relwidth=0.76)

l2 = Label(root,text="视频地址:")
l2.place(relx=0.02,rely=0.18,relheight=0.08,relwidth=0.06)
entry_video_url = Entry(root)
entry_video_url.place(relx=0.08,rely=0.18,relheight=0.08,relwidth=0.76)

button_play = Button(root,text="解析",command=play_video)
button_play.place(relx=0.85,rely=0.177,relheight=0.08)
button_clear = Button(root,text="清空",command=clear)
button_clear.place(relx=0.92,rely=0.177,relheight=0.08)

l3 = Label(root,text='运行状态:')
l3.place(relx=0.4,rely=0.28,relheight=0.08,relwidth=0.06)
text = Text(root)
text.place(relx=0.08,rely=0.35,relheight=0.5,relwidth=0.76)

cbox['value'] = tuple(play_url_list)
#通过 current() 设置下拉菜单选项的默认值
cbox.current(0)

# 绑定下拉菜单事件
cbox.bind("<<ComboboxSelected>>",func)


root.mainloop()
