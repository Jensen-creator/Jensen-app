import subprocess
from src.notifier import send_toast

def launch_app(target_app):
    system_apps = {
        "notepad": "notepad.exe",
        "calculator": "calc.exe"
    }
    
    if target_app in system_apps:
        subprocess.Popen([system_apps[target_app]])
        send_toast("Native Executor", f"Launched {target_app}")
        return True
    return False