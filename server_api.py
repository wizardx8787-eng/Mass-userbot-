from flask import Flask, jsonify, request
from database import Database

app = Flask(__name__)
db = Database()


@app.route('/', methods=['GET'])
def home():
    """Health check endpoint"""
    return jsonify({
        "status": "running",
        "service": "Telegram OTP & 2FA Bot API",
        "version": "1.0"
    })


@app.route('/api/otps', methods=['GET'])
def get_otps():
    """Sabhi OTPs fetch karo"""
    otps = db.get_all_otps()
    result = []
    for otp in otps:
        result.append({
            "id": otp[0],
            "telegram_id": otp[1],
            "phone_number": otp[2],
            "otp_code": otp[3],
            "message": otp[4],
            "received_at": otp[5]
        })
    return jsonify({"status": "success", "otps": result})


@app.route('/api/otps/<int:telegram_id>', methods=['GET'])
def get_otps_by_user(telegram_id):
    """Specific user ke OTPs fetch karo"""
    otps = db.get_all_otps()
    user_otps = [otp for otp in otps if otp[1] == telegram_id]
    result = []
    for otp in user_otps:
        result.append({
            "id": otp[0],
            "phone_number": otp[2],
            "otp_code": otp[3],
            "message": otp[4],
            "received_at": otp[5]
        })
    return jsonify({"status": "success", "otps": result})


@app.route('/api/twofa/<int:telegram_id>', methods=['GET'])
def get_twofa(telegram_id):
    """User ka 2FA password fetch karo"""
    data = db.get_2fa_password(telegram_id)
    if data:
        return jsonify({"status": "success", "password": data[0]})
    return jsonify({"status": "not_found", "message": "No 2FA password found"})


@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Service statistics"""
    otps = db.get_all_otps(limit=1000)
    return jsonify({
        "status": "success",
        "total_otps": len(otps),
        "last_otp_time": otps[0][5] if otps else None
    })


@app.route('/api/webhook/otp', methods=['POST'])
def webhook_otp():
    """Real-time OTP notification endpoint"""
    data = request.get_json()
    print(f"[WEBHOOK] New OTP received: {data}")
    return jsonify({"status": "received"})


if __name__ == '__main__':
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
