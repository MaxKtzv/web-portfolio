import smtplib
from typing import Optional

from flask import Flask, redirect, render_template, request
from werkzeug import Response

from services.smtp import send_email

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/<string:page_name>")
def get_page(page_name):
    return render_template(page_name)


@app.route(
    "/submit_form",
    methods=["POST", "GET"],
)
def submit_form() -> Optional[Response]:
    if request.method == "POST":
        data: dict = request.form.to_dict()
        try:
            send_email(data)
            return redirect("/thankyou.html")
        except TimeoutError as e:
            print("Timeout: %s\n" % e)
            return redirect("/error.html")
        except smtplib.SMTPException as e:
            print("SMTP error: %s\n" % e)
            return redirect("/error.html")
