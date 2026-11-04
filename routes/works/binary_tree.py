from flask import render_template, request, session, flash
from . import works_bp
from models.binary_tree import BinaryTree


def _build_tree_from_session():
    tree = BinaryTree()
    values = session.get('tree_values', [])
    for val in values:
        tree.insert(val)
    return tree, values


@works_bp.route('/binarytree', methods=['GET', 'POST'])
def binary_tree_view():
    if 'tree_values' not in session:
        session['tree_values'] = []

    tree, values = _build_tree_from_session()
    search_result = None

    if request.method == 'POST':
        action = request.form.get('action')
        raw_val = request.form.get('value', '').strip()

        val = None
        if raw_val:
            try:
                val = int(raw_val)
            except ValueError:
                flash(f"Invalid input '{raw_val}'. Must be an integer.", "error")

        if action == 'insert' and val is not None:
            if val in values:
                flash(f"Value {val} already exists in the tree.", "error")
            else:
                values.append(val)
                session['tree_values'] = values
                tree.insert(val)
                flash(f"Inserted: {val}", "success")

        elif action == 'delete' and val is not None:
            if val in values:
                tree.root = tree.delete_node(tree.root, val)
                values.remove(val)
                session['tree_values'] = values
                flash(f"Deleted: {val}", "success")
            else:
                flash(f"Value {val} not found in the tree.", "error")

        elif action == 'search' and val is not None:
            match = tree.search(tree.root, val)
            if match:
                search_result = f"Key {val} found in tree."
                flash(search_result, "success")
            else:
                search_result = f"Key {val} NOT found."
                flash(search_result, "error")

        elif action == 'clear':
            session['tree_values'] = []
            tree = BinaryTree()
            flash("Binary tree cleared.", "success")

    post_order = tree.post_traversal(tree.root)
    tree_list = tree.get_inorder_list() if hasattr(tree, 'get_inorder_list') else tree.get_inorder(tree.root)
    tree_dict = tree.to_dict() if hasattr(tree, 'to_dict') else None

    return render_template(
        'binary.html',
        tree=tree_list,
        tree_dict=tree_dict,
        post_order=post_order,
        search_result=search_result
    )
