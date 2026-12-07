"""Flask inventory management API."""

from flask import Blueprint, abort, jsonify

bp = Blueprint("inventory", __name__, url_prefix="/inventory")


@bp.route("/items", methods=["GET"])
def list_items() -> object:
    """List all inventory items."""
    return jsonify([])


@bp.route("/items/<int:item_id>", methods=["GET", "DELETE"])
def item_detail(item_id: int) -> object:
    """Fetch or delete an inventory item by ID."""
    if item_id <= 0:
        abort(404)
    return jsonify({"id": item_id})
