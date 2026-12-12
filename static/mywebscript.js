let RunSentimentAnalysis = () => {
    const textToAnalyze = document.getElementById("textToAnalyze").value;
    const response = document.getElementById("system_response");

    if (!textToAnalyze.trim()) {
        response.textContent = "Invalid text! Please try again!";
        return;
    }

    const xhttp = new XMLHttpRequest();
    xhttp.onreadystatechange = function () {
        if (this.readyState === 4 && this.status === 200) {
            response.textContent = xhttp.responseText;
        }
    };
    xhttp.open("GET", "emotionDetector?textToAnalyze=" +
        encodeURIComponent(textToAnalyze), true);
    xhttp.send();
};
