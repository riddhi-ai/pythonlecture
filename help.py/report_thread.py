# from threading import Thread
# from time import sleep

# def generate_report():
#     sleep(5)
#     print("Report Generation Started")


# report_thread= Thread(target=generate_report)
# report_thread.start()
# report_thread.join()
# print("Result Printed")



from threading import Thread
from time import sleep

def generate_report():
    sleep(5)
    print("Report Generation Started")

report_thread= Thread(target=generate_report)
report_thread.start()
report_thread.join()
print("REPORT IS READY")