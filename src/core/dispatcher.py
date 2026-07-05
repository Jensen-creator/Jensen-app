from src.core.actions.apps import launch_app
from src.notifier import send_toast

def dispatch_command(command_text):
    command_clean = command_text.lower().strip()
    
    # Scaling pattern: Check App actions
    if "open" in command_clean:
        target = command_clean.replace("open", "").strip()
        if launch_app(target):
            return
            
    # If no modules understand the command
    send_toast("Jensen Core", f"Command unrecognized: '{command_clean}'")