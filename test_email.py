print("Script started!")
print("=" * 50)

try:
    import smtplib
    print("✓ smtplib imported")
    from email.mime.text import MIMEText
    print("✓ email.mime.text imported")
    from email.mime.multipart import MIMEMultipart
    print("✓ email.mime.multipart imported")
    import csv
    print("✓ csv imported")
    import getpass
    print("✓ getpass imported")
    
    print("\nAll imports successful!")
    print("=" * 50)
    
    # Simple test
    sender = input("\nEnter your email: ")
    print(f"You entered: {sender}")
    
    print("\nScript completed successfully!")
    
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()

input("\nPress Enter to close...")