from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.models import Item

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def index():
    items = Item.query.order_by(Item.created_at.desc()).all()
    return render_template("index.html", items=items)

@main_bp.route("/add", methods=["POST"])
def add_item():
    name = request.form.get("name", "").strip()
    if name:
        item = Item(name=name)
        db.session.add(item)
        db.session.commit()
    return redirect(url_for("main.index"))

@main_bp.route("/delete/<int:item_id>", methods=["POST"])
def delete_item(item_id):
    item = Item.query.get_or_404(item_id)
    db.session.delete(item)
    db.session.commit()
    return redirect(url_for("main.index"))
