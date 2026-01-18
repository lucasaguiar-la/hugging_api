async function loadContent() {
    let title = document.getElementById("phrase-title");
    let answer = document.getElementById("awnser");

    try {
        const response = await fetch("http://localhost:8000/phrase");

        if (!response.ok) {
            throw new Error(`Erro HTTP: ${response.status}`);
        }

        const data = await response.json();

        title.innerText = data.phrase;
        answer.innerText = data.answer;

    } catch (error) {
        answer.innerText = "Erro ao carregar conteúdo.";
        answer.style.color = "red";
        document.getElementById("awnser").style.color = "red";
        console.error(error);
    }
}

loadContent();
