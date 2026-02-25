from pywinauto import Application
import time



# Attach to the running app
app = Application(backend="uia").start(r"D:\Program Files\ElisaSoftWare\ELIASA-SoftWare.exe")
dlg = app.window(title="Elisa Microplate Reader")
#dlg.wait("visible", timeout=10)


# Click Login button
dlg.child_window(title="Login", auto_id="btnOK", control_type="Button").click_input()


dlg.wait("visible", timeout=10)
time.sleep(5)


#"scrapping" the UI
for child in dlg.children():
    print(child.window_text(), child.element_info.control_type)

# clicking the test button

try:
    test_btn = dlg.child_window(title="Test", control_type="Button")
    test_btn.wait("visible", timeout=10)
    test_btn.click_input()
    print(" Successfully clicked the 'Test' button.")
except Exception as e:
    print(" Failed to click 'Test' button:", e)


#"scrapping" the UI 2nd time
time.sleep(5)
'''
for child in dlg.children():
    print(child.window_text(), child.element_info.control_type)

# checking the absorbance button 
# Now list all elements again

for child in dlg.descendants():
    name = child.window_text()
    if "Absorb" in name:
        print("Found:", name, "Type:", child.element_info.control_type)
'''

dlg.child_window(title="Absorbance Test", control_type="TabItem").click_input()
print(" Successfully clicked the 'Absorbance Test' button.")
#time.sleep(5)

'''
for child in dlg.descendants():
    name = child.window_text()
    if "Read" in name:
        print("Found:", name, "Type:", child.element_info.control_type)
'''

dlg.child_window(title="OP/CL", control_type="Button").click_input()
time.sleep(2)
dlg.child_window(title="Read", control_type="Button").click_input()
