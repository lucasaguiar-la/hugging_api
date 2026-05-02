async function loadContent() {
    let title = document.getElementById("phrase-title");
    let answer = document.getElementById("awnser");

    try {
        const response = await fetch("http://localhost:8002/phrase");

        if (!response.ok || !response.status == 200) {
            console.log(`Algo deu errado na requisição: ${response}`);
            throw new Error(`Erro HTTP: ${response.status}`);
        }

        const data = await response.json();

        title.innerText = data.phrase ? (data.phrase) : "";
        answer.innerText = data.answer ? (data.answer) : "Nenhuma frase disponível no momento...";

    } catch (error) {
        answer.innerText = "Erro ao carregar conteúdo.";
        answer.style.color = "red";
        document.getElementById("awnser").style.color = "red";
        console.error(error);
    }
}

loadContent();
