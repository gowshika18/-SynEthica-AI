
function makeDecision() {
    const income = document.getElementById("income").value;
    const region = document.getElementById("region").value;

    fetch("http://127.0.0.1:5000/decision", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({income: income, region: region})
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("decision").innerText = "Decision: " + data.decision;
        document.getElementById("score").innerText = "Score: " + data.score;
        document.getElementById("fairness").innerText = "Fairness: " + data.fairness;
        document.getElementById("explanation").innerText = data.explanation;
    });
}
