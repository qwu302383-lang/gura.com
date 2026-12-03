import os
from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException
from backend.config import FRONTEND_STATIC_DIR, FRONTEND_TEMPLATE_DIR
from backend.routes import chat_bp, collab_bp, main_bp, system_bp

def create_app():
    """建立並配置 Flask 應用實例 (後端應用工廠)"""
    app = Flask(
        __name__,
        template_folder=FRONTEND_TEMPLATE_DIR,
        static_folder=FRONTEND_STATIC_DIR
    )
    app.json.ensure_ascii = False

    # 註冊後端模組化路由藍圖
    app.register_blueprint(main_bp)
    app.register_blueprint(chat_bp)
    app.register_blueprint(collab_bp)
    app.register_blueprint(system_bp)

    @app.errorhandler(Exception)
    def handle_api_exception(error):
        if request.path.startswith("/api/"):
            code = error.code if isinstance(error, HTTPException) else 500
            return jsonify({"error": f"伺服器內部錯誤 ({code}): {error}"}), code
        if isinstance(error, HTTPException):
            return error
        return jsonify({"error": str(error)}), 500

    return app

__all__ = ["create_app"]
