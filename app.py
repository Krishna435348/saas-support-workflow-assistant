
from flask import Flask, render_template, request, redirect, url_for, flash
from database import (
    initialize_database,
    create_ticket,
    get_all_tickets,
    update_ticket_status
)
from ticket_analyzer import analyze_ticket

app = Flask(__name__)
app.secret_key = "support-workflow-demo-secret"


@app.route("/")
def dashboard():
    tickets = get_all_tickets()

    stats = {
        "total": len(tickets),
        "open": sum(t["status"] == "Open" for t in tickets),
        "in_progress": sum(t["status"] == "In Progress" for t in tickets),
        "resolved": sum(t["status"] == "Resolved" for t in tickets),
        "high_priority": sum(t["priority"] == "High" for t in tickets)
    }

    return render_template(
        "dashboard.html",
        tickets=tickets,
        stats=stats
    )


@app.route("/create-ticket", methods=["POST"])
def create_new_ticket():
    customer_name = request.form.get("customer_name", "").strip()
    customer_email = request.form.get("customer_email", "").strip()
    message = request.form.get("message", "").strip()

    if not customer_name or not customer_email or not message:
        flash("Please complete all fields.", "error")
        return redirect(url_for("dashboard"))

    analysis = analyze_ticket(message)

    create_ticket(
        customer_name,
        customer_email,
        message,
        analysis["category"],
        analysis["priority"]
    )

    flash("Ticket created and analyzed successfully.", "success")
    return redirect(url_for("dashboard"))


@app.route("/update-status/<int:ticket_id>", methods=["POST"])
def update_status(ticket_id):
    status = request.form.get("status", "")

    try:
        updated = update_ticket_status(ticket_id, status)

        if updated:
            flash("Ticket status updated.", "success")
        else:
            flash("Ticket not found.", "error")

    except ValueError:
        flash("Invalid ticket status.", "error")

    return redirect(url_for("dashboard"))


@app.route("/analyze-preview", methods=["POST"])
def analyze_preview():
    message = request.form.get("message", "").strip()

    if not message:
        flash("Enter a message to analyze.", "error")
        return redirect(url_for("dashboard"))

    analysis = analyze_ticket(message)

    return render_template(
        "analysis.html",
        analysis=analysis,
        message=message
    )


if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)
