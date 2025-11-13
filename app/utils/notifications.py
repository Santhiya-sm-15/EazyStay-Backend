from typing import Optional
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)

# Email configuration
conf = ConnectionConfig(
    MAIL_USERNAME=settings.mail_username,
    MAIL_PASSWORD=settings.mail_password,
    MAIL_FROM=settings.mail_from,
    MAIL_PORT=settings.mail_port,
    MAIL_SERVER=settings.mail_server,
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True,
    VALIDATE_CERTS=True
)

fm = FastMail(conf)

async def send_booking_confirmation_email(to_email: str, user_name: str, booking_id: str, check_in: str, check_out: str, rooms: list[int], total_amount: float):
    """Send booking confirmation email."""
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
            .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
            .header {{ background-color: #4CAF50; color: white; padding: 20px; text-align: center; }}
            .content {{ background-color: #f9f9f9; padding: 30px; border-radius: 5px; margin-top: 20px; }}
            .details {{ background-color: #fff; padding: 20px; border: 1px solid #ddd; border-radius: 5px; margin-top: 10px; }}
            .details p {{ margin: 5px 0; }}
            .footer {{ text-align: center; margin-top: 30px; font-size: 12px; color: #777; }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>Booking Confirmation</h1>
            </div>
            <div class="content">
                <p>Hi {user_name},</p>
                <p>🎉 Your booking has been successfully confirmed!</p>
                <div class="details">
                    <p><strong>Booking ID:</strong> {booking_id}</p>
                    <p><strong>Room:</strong>{", ".join(map(str, rooms))}</p>
                    <p><strong>Check-In:</strong> {check_in}</p>
                    <p><strong>Check-Out:</strong> {check_out}</p>
                    <p><strong>Total Amount:</strong> ₹{total_amount:.2f}</p>
                </div>
                <p>We look forward to hosting you. If you have any questions, feel free to contact our support team.</p>
                <p>Have a pleasant stay!</p>
            </div>
            <div class="footer">
                <p>&copy; 2025 EazyStay. All rights reserved.</p>
            </div>
        </div>
    </body>
    </html>
    """

    message = MessageSchema(
        subject=f"Booking Confirmation - #{booking_id}",
        recipients=[to_email],
        body=html_content,
        subtype="html"
    )

    try:
        await fm.send_message(message)
        logger.info(f"✅ Booking confirmation email sent to {to_email}")
    except Exception as e:
        logger.error(f"❌ Failed to send booking confirmation email to {to_email}: {e}")