from plyer import notification

def send_toast(title, message):
    try:
        notification.notify(
            title=title,
            message=message,
            app_name="Jensen Native",
            timeout=3
        )
    except Exception as e:
        print(f"Notification failed: {e}")