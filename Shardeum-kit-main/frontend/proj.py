# app.py
import streamlit as st
import time
import random
from datetime import datetime

# --------------------------
# Simulated Blockchain Logger
# --------------------------
class Blockchain:
    def __init__(self):
        self.logs = []

    def add_log(self, task):
        self.logs.append(task)

# --------------------------
# AI Task Classifier
# --------------------------
def classify_task(task_text):
    task_lower = task_text.lower()
    if any(word in task_lower for word in ['buy', 'interested', 'purchase']):
        task_type = "Lead"
    elif any(word in task_lower for word in ['help', 'issue', 'problem']):
        task_type = "Support"
    else:
        task_type = "Spam"
    priority = random.choice(['High', 'Medium', 'Low'])
    return task_type, priority

# --------------------------
# Action Modules
# --------------------------
def handle_lead(task):
    # Simulate sending follow-up email
    return f"Lead Follow-up: Sent email for '{task['text']}'"

def handle_support(task):
    # Simulate automated support response
    return f"Support Response: Sent solution for '{task['text']}'"

def handle_spam(task):
    return f"Spam Discarded: '{task['text']}'"

# --------------------------
# Task Automation System
# --------------------------
class TaskAutomation:
    def __init__(self):
        self.total_tasks = 0
        self.time_saved = 0
        self.task_distribution = {"Lead":0, "Support":0, "Spam":0}
        self.blockchain = Blockchain()
        self.actions_taken = []

    def process_task(self, task_text):
        start_time = time.time()
        self.total_tasks += 1

        task_type, priority = classify_task(task_text)
        self.task_distribution[task_type] += 1

        task = {
            "text": task_text,
            "type": task_type,
            "priority": priority,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        # Perform task
        if task_type == "Lead":
            action_result = handle_lead(task)
        elif task_type == "Support":
            action_result = handle_support(task)
        else:
            action_result = handle_spam(task)

        self.actions_taken.append(action_result)

        # Log task
        self.blockchain.add_log(task)

        # Calculate time saved (simulated)
        end_time = time.time()
        human_time = random.randint(5, 10)
        self.time_saved += human_time - (end_time - start_time)

    def dashboard_metrics(self):
        return {
            "Total Tasks": self.total_tasks,
            "Time Saved (sec)": int(self.time_saved),
            "Task Distribution": self.task_distribution,
            "Transparency Logs": len(self.blockchain.logs),
            "Actions Taken": self.actions_taken
        }

# --------------------------
# Streamlit App UI
# --------------------------
st.set_page_config(page_title="AI Task Automation Dashboard", layout="wide")
st.title("AI + Blockchain Task Automation System")

# Initialize system
if 'system' not in st.session_state:
    st.session_state.system = TaskAutomation()

system = st.session_state.system

# User input
task_input = st.text_input("Enter a new task:")
if st.button("Submit Task"):
    if task_input.strip() != "":
        system.process_task(task_input)
        st.success("Task processed and logged!")
    else:
        st.warning("Please enter a valid task.")

# Dashboard Metrics
metrics = system.dashboard_metrics()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Tasks", metrics["Total Tasks"])
col2.metric("Time Saved (sec)", metrics["Time Saved (sec)"])
col3.metric("Transparency Logs", metrics["Transparency Logs"])
col4.metric("Leads", metrics["Task Distribution"]["Lead"])

st.subheader("Task Distribution")
st.bar_chart(metrics["Task Distribution"])

st.subheader("Actions Taken by AI")
for action in metrics["Actions Taken"]:
    st.write(action)

st.subheader("Transparency Logs")
st.table(system.blockchain.logs)