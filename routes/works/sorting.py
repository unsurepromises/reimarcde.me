import random
from flask import render_template, request, session, flash
from . import works_bp
from models.sorting import (
    BubbleSort,
    SelectionSort,
    InsertionSort,
    MergeSort,
    QuickSort,
)

SORTERS = {
    "bubble": ("Bubble Sort", BubbleSort),
    "selection": ("Selection Sort", SelectionSort),
    "insertion": ("Insertion Sort", InsertionSort),
    "merge": ("Merge Sort", MergeSort),
    "quick": ("Quicksort", QuickSort),
}


def _parse_numbers(raw_input):
    """Parses comma- or space-separated integers into a list."""
    tokens = raw_input.replace(",", " ").split()
    if not tokens:
        return None
    numbers = [int(tok) for tok in tokens]
    if len(numbers) > 30:
        raise ValueError("Keep array size at 30 elements or fewer for step tracing.")
    return numbers


@works_bp.route("/sorting", methods=["GET", "POST"])
def sorting_view():
    if "sort_array" not in session:
        session["sort_array"] = [42, 17, 8, 91, 23, 5, 64, 12]

    original_array = session["sort_array"]
    sorted_array = None
    steps = []
    comparisons = 0
    swaps = 0
    selected_algo = "bubble"
    algo_label = None

    if request.method == "POST":
        action = request.form.get("action")
        selected_algo = request.form.get("algorithm", "bubble")
        raw_numbers = request.form.get("numbers", "").strip()

        if action == "random":
            original_array = [random.randint(1, 99) for _ in range(10)]
            session["sort_array"] = original_array
            flash("Generated new 10-element random array.", "success")

        elif action == "clear":
            original_array = []
            session["sort_array"] = []
            flash("Array cleared.", "success")

        elif action in ("set_array", "sort"):
            # Update session array if new numbers were typed in the input box
            if raw_numbers:
                try:
                    parsed = _parse_numbers(raw_numbers)
                    if parsed is not None:
                        original_array = parsed
                        session["sort_array"] = original_array
                except ValueError as err:
                    flash(f"Invalid input: {err}", "error")
                    return render_template(
                        "sorting.html",
                        original_array=original_array,
                        sorted_array=sorted_array,
                        steps=steps,
                        comparisons=comparisons,
                        swaps=swaps,
                        selected_algo=selected_algo,
                        algo_label=algo_label,
                    )

            if action == "sort":
                if not original_array:
                    flash("Array is empty. Enter numbers or generate a random list first.", "error")
                elif selected_algo not in SORTERS:
                    flash("Unknown sorting algorithm selected.", "error")
                else:
                    algo_label, sorter_cls = SORTERS[selected_algo]
                    sorter = sorter_cls()
                    sorted_array = sorter.sort(original_array)
                    steps = sorter.steps
                    comparisons = sorter.comparisons
                    swaps = sorter.swaps
                    flash(f"Sorted {len(original_array)} elements using {algo_label}.", "success")

    return render_template(
        "sorting.html",
        original_array=original_array,
        sorted_array=sorted_array,
        steps=steps,
        comparisons=comparisons,
        swaps=swaps,
        selected_algo=selected_algo,
        algo_label=algo_label,
    )