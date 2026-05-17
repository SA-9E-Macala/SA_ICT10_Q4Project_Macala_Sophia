from pyscript import document

import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR)

import matplotlib
matplotlib.use("AGG")

import numpy as np
import matplotlib.pyplot as plt
import io
import base64

# preload matplotlib quietly
plt.figure()
plt.plot([0, 1], [0, 1])
plt.close()

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
absences = []

def add_absence(e):

    output = document.getElementById("output")

    day = document.getElementById("day").value
    absence = document.getElementById("absence").value

    if absence == "":
        output.innerHTML = "❌ Please enter the number of absences."
        return

    absence = int(absence)

    # prevents duplicate day entries
    if day in days[:len(absences)]:
        output.innerHTML = "❌ Attendance for this day is already recorded."
        return

    absences.append(absence)

    output.innerHTML = f"✅ {absence} absences recorded for {day}."

    document.getElementById("absence").value = ""


def generate_graph(e):

    output = document.getElementById("output")

    if len(absences) == 0:
        output.innerHTML = "❌ Please add attendance data first."
        return

    # converts list into numpy array
    values = np.array(absences)

    # clears old graph
    plt.clf()

    # creates line graph
    plt.plot(
        days[:len(values)],
        values,
        marker="o",
        linewidth=3
    )

    plt.title("Weekly Attendance Tracker")
    plt.xlabel("Days")
    plt.ylabel("Number of Absences")
    plt.grid(True)

    plt.tight_layout()

    # saves graph into memory
    buffer = io.BytesIO()
    plt.savefig(buffer, format="png")
    plt.close()

    # converts graph into base64 image
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.read()).decode()

    # displays graph in html
    graph = document.getElementById("graph")
    graph.src = f"data:image/png;base64,{image_base64}"

    output.innerHTML = "📊 Attendance graph generated successfully!"