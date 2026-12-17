# systemctl gui

import subprocess
from tkinter import *
import time


check_root = str(subprocess.check_output("whoami").decode("utf-8").strip())
user_check = "root"
ext_service = ".service"

good_color = "#4eb04c"
bad_color = "#e41414"
wait_status = "Awaiting status"


def errFunction():

    class ErrorWindow:

        err_window = Tk()
        err_window.title("Error Root User")
        err_window.geometry("260x60")

        err_msg = Label(err_window,
                        text="You must be in root to use this program!")

    ErrorWindow.err_msg.pack()
    ErrorWindow.err_window.mainloop()



def main():


    class WindowRoot:

        root = Tk()
        root.title("systemctl gui")
        root.geometry("400x600")
        root.resizable(width=False,height=False)
        root.config(
            bg="#8b8b8b"
        )
        root_label = Label(
            bg="#5f5f5f",
            text="Systemctl GUI"
        )

        inp_title = Label(
            text="please enter a service"
        )

        current_time = time.asctime()

        time_label = Label(
            text=f"time of use: {current_time}"
        )


        def restartFunction():

            srvice_input = FunctionWindowClass.service_text.get(1.0,"end").strip()+ext_service
            restart_system = subprocess.getstatusoutput(f"systemctl restart {srvice_input}")[0]


            if restart_system != 0:
                FunctionWindowClass.status_restart.config(
                    text=f"{srvice_input} failed",
                    bg=bad_color
                )

            else:
                FunctionWindowClass.status_restart.config(
                    text=f"{srvice_input} restarted!",
                    bg=good_color
                )


        def startFunction():

            start_input = FunctionWindowClass.service_text.get(1.0,"end").strip()+ext_service            
            start_service = subprocess.getstatusoutput(f"systemctl start {start_input}")[0]


            if start_service != 0:
                FunctionWindowClass.status_start.config(
                    text=f"{start_input} failed",
                    bg=bad_color
                )

            else:
                FunctionWindowClass.status_start.config(
                    text=f"{start_input} started!",
                    bg=good_color
                )

        def stop_serviceFunction():

            stop_input = FunctionWindowClass.service_text.get(1.0,"end").strip()+ext_service
            stop_service = subprocess.getstatusoutput(f"systemctl stop {stop_input}")[0]

            if stop_service != 0:
                FunctionWindowClass.stop_label.config(
                    text=f"{stop_input} failed",
                    bg=bad_color
                )

            else:
                FunctionWindowClass.stop_label.config(
                    text=f"{stop_input} stopped!",
                    bg=good_color
                )


        def enableFunction():

            enable_input = FunctionWindowClass.service_text.get(1.0,"end").strip()+ext_service
            enable_service = subprocess.getstatusoutput(f"systemctl enable {enable_input}")[0]

            if enable_service != 0:

                FunctionWindowClass.enable_label.config(
                    text=f"{enable_input} failed",
                    bg=bad_color
                )

            else:

                FunctionWindowClass.enable_label.config(
                    text=f"{enable_input} enabled!",
                    bg=good_color
                )


        def disableFunction():

            disable_input = FunctionWindowClass.service_text.get(1.0,"end").strip()+ext_service
            disbale_service = subprocess.getstatusoutput(f"systemctl disable {disable_input}")[0]

            if disbale_service != 0:

                FunctionWindowClass.disable_button.config(
                    WindowRoot.root,
                    text=f"{disable_input} failed",
                    bg=bad_color
                )

            else:

                FunctionWindowClass.disable_label.config(
                    text=f"{disable_input} disabled!",
                    bg=good_color
                )





    class FunctionWindowClass:

        service_text = Text(
            WindowRoot.root,
            height=1,
            width=30
        )

        restart_button = Button(
            WindowRoot.root,
            text="restart",
            command=WindowRoot.restartFunction
        )

        start_service_button = Button(
            WindowRoot.root,
            text="start",
            command=WindowRoot.startFunction
        )

        status_start = Label(
            WindowRoot.root,
            text=wait_status,
            border=0
        )

        status_restart = Label(
            WindowRoot.root,
            border=0,
            text=wait_status
        )

        stop_button = Button(
            WindowRoot.root,
            text="stop",
            command=WindowRoot.stop_serviceFunction
        )

        stop_label = Label(
            WindowRoot.root,
            text=wait_status,
            border=0
        )

        enable_button = Button(
            WindowRoot.root,
            text="enable",
            command=WindowRoot.enableFunction
        )

        enable_label = Label(
            WindowRoot.root,
            text=wait_status,
            border=0
        )


        disable_button = Button(
            WindowRoot.root,
            text="disable",
            command=WindowRoot.disableFunction
        )

        disable_label = Label(
            WindowRoot.root,
            text=wait_status,
            border=0
        )



    FunctionWindowClass.restart_button.pack()
    FunctionWindowClass.restart_button.place(x=5,y=260)
    FunctionWindowClass.status_restart.pack()
    FunctionWindowClass.status_restart.place(x=5,y=300)


    FunctionWindowClass.start_service_button.pack()
    FunctionWindowClass.start_service_button.place(x=5,y=350)
    FunctionWindowClass.status_start.pack()
    FunctionWindowClass.status_start.place(x=5,y=390)


    FunctionWindowClass.stop_button.pack()
    FunctionWindowClass.stop_button.place(x=5,y=430)
    FunctionWindowClass.stop_label.pack()
    FunctionWindowClass.stop_label.place(x=5,y=470)


    FunctionWindowClass.enable_button.pack()
    FunctionWindowClass.enable_button.place(x=5,y=50)
    FunctionWindowClass.enable_label.pack()
    FunctionWindowClass.enable_label.place(x=5,y=90)


    FunctionWindowClass.disable_button.pack()
    FunctionWindowClass.disable_button.place(x=175,y=50)
    FunctionWindowClass.disable_label.pack()
    FunctionWindowClass.disable_label.place(x=175,y=90)


    FunctionWindowClass.service_text.pack()
    FunctionWindowClass.service_text.place(x=70,y=200)


    WindowRoot.time_label.pack()
    WindowRoot.time_label.place(x=80,y=570)    
    WindowRoot.inp_title.pack()
    WindowRoot.inp_title.place(x=125,y=170)
    WindowRoot.root_label.pack()
    WindowRoot.root.mainloop()




if check_root != user_check:

    errFunction()
    quit()

main()