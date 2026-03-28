email = input("Enter an email address: ").strip()

if "@" in email:
    username, domain = email.split("@", 1)
    print("📧 Username:", username)
    print("🌐 Domain:", domain)
else:
    print("❌ Invalid email format.")
