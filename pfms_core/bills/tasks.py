from django.utils import timezone
from django.core.mail import send_mail
from .models import Bill

def send_bill_reminders():
    today = timezone.now().date()
    upcoming_bills = Bill.objects.filter(due_date=today + timezone.timedelta(days=1), is_paid=False)

    for bill in upcoming_bills:
        subject = f"Reminder: Your {bill.category} bill is due soon!"
        message = (
            f"Hi {bill.user.username},\n\n"
            f"This is a friendly reminder that your {bill.category} bill "
            f"of ₹{bill.amount} is due on {bill.due_date}.\n\n"
            "Please make the payment to avoid penalties.\n\n"
            "Best regards,\nPFMS Team"
        )

        send_mail(subject, message, None, [bill.user.email])
