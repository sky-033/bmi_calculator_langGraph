"""Sequential LangGraph BMI Calculator workflow (non-LLM)."""

from typing import TypedDict

from langgraph.graph import END, START, StateGraph


class BMIState(TypedDict, total=False):
    """Shared state passed across the BMI workflow nodes."""

    weight_kg: float
    height_m: float
    bmi: float
    category: str


def calculate_bmi(state: BMIState) -> BMIState:
    """Compute BMI from weight (kg) and height (m) and store it in state."""
    weight = state["weight_kg"]
    height = state["height_m"]
    if height <= 0:
        raise ValueError("height_m must be greater than 0")
    if weight <= 0:
        raise ValueError("weight_kg must be greater than 0")

    bmi = weight / (height**2)
    return {**state, "bmi": round(bmi, 2)}


def label_bmi(state: BMIState) -> BMIState:
    """Assign a BMI category label based on the computed BMI."""
    bmi = state["bmi"]

    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    return {**state, "category": category}


def build_bmi_workflow():
    """Build and compile the sequential BMI StateGraph."""
    graph = StateGraph(BMIState)

    graph.add_node("calculate_bmi", calculate_bmi)
    graph.add_node("label_bmi", label_bmi)

    graph.add_edge(START, "calculate_bmi")
    graph.add_edge("calculate_bmi", "label_bmi")
    graph.add_edge("label_bmi", END)

    return graph.compile()


if __name__ == "__main__":
    workflow = build_bmi_workflow()
    initial_state: BMIState = {"weight_kg": 80, "height_m": 1.73}
    final_state = workflow.invoke(initial_state)
    print(final_state)
