document.addEventListener("DOMContentLoaded", () => {

    const canvas = document.getElementById("equipmentChart");
    if (!canvas) return;

    const id = window.location.pathname.split("/").pop();

    // =============================
    // Gráfico
    // =============================

    const chart = new Chart(canvas, {

        type: "line",

        data: {

            labels: [],

            datasets: [

                {
                    label: "Temperatura (°C)",
                    data: [],
                    borderColor: "#F59E0B",
                    backgroundColor: "rgba(245,158,11,.15)",
                    borderWidth: 3,
                    tension: .35
                },

                {
                    label: "Corrente (A)",
                    data: [],
                    borderColor: "#3B82F6",
                    backgroundColor: "rgba(59,130,246,.15)",
                    borderWidth: 3,
                    tension: .35
                },

                {
                    label: "RPM",
                    data: [],
                    borderColor: "#10B981",
                    backgroundColor: "rgba(16,185,129,.15)",
                    borderWidth: 3,
                    tension: .35,
                    yAxisID: "y1"
                }

            ]

        },

        options: {

            responsive: true,
            maintainAspectRatio: false,

            interaction: {

                mode: "index",
                intersect: false

            },

            plugins: {

                legend: {

                    labels: {

                        color: "#fff"

                    }

                }

            },

            scales: {

                x: {

                    ticks: {

                        color: "#94A3B8"

                    }

                },

                y: {

                    beginAtZero: false,

                    ticks: {

                        color: "#94A3B8"

                    }

                },

                y1: {

                    position: "right",

                    beginAtZero: false,

                    ticks: {

                        color: "#94A3B8"

                    },

                    grid: {

                        drawOnChartArea: false

                    }

                }

            }

        }

    });

    // =====================================================
    // KPIs
    // =====================================================

    function atualizarHealth(dados) {

        const healthValue = document.getElementById("healthValue");
        const healthCard = document.getElementById("healthCard");

        if (!healthValue || !healthCard) return;

        const health = dados.health;

        healthValue.innerHTML = health + "%";

        healthCard.classList.remove(
            "health-good",
            "health-warning",
            "health-danger"
        );

        if (health >= 90) {

            healthCard.classList.add("health-good");

        } else if (health >= 70) {

            healthCard.classList.add("health-warning");

        } else {

            healthCard.classList.add("health-danger");

        }

    }

    // =====================================================
    // NEXUS IA
    // =====================================================

    function atualizarIA(dados) {

        const iaNivel = document.getElementById("iaNivel");
        const iaMensagem = document.getElementById("iaMensagem");

        if (!iaNivel || !iaMensagem || !dados.ia) return;

        iaNivel.innerHTML =
            `${dados.ia.icone} ${dados.ia.nivel}`;

        iaMensagem.innerHTML =
            dados.ia.mensagem;

    }

    // =====================================================
    // ALARMES
    // =====================================================

    function atualizarAlarmes(historico) {

        const alarmBox = document.getElementById("alarmBox");

        if (!alarmBox) return;

        const temperatura = historico.temperatura.at(-1);
        const corrente = historico.corrente.at(-1);
        const rpm = historico.rpm.at(-1);

        let mensagens = [];

        if (temperatura > 65)
            mensagens.push("🔥 Temperatura elevada");

        if (corrente > 44)
            mensagens.push("⚡ Corrente elevada");

        if (rpm > 1740)
            mensagens.push("🚨 RPM elevado");

        if (mensagens.length > 0) {

            alarmBox.style.display = "block";
            alarmBox.innerHTML = mensagens.join("<br>");

        } else {

            alarmBox.style.display = "none";

        }

    }

    // =====================================================
    // TIMELINE
    // =====================================================

    async function atualizarTimeline() {

        const timeline = document.getElementById("timelineEventos");

        if (!timeline) return;

        const resposta = await fetch(`/api/eventos/${id}`);
        const eventos = await resposta.json();

        timeline.innerHTML = "";

        eventos.forEach(evento => {

            timeline.innerHTML += `

                <div class="timeline-item">

                    <span class="timeline-hora">
                        ${evento.data}
                    </span>

                    <div class="timeline-card">

                        <strong>${evento.tipo}</strong>

                        <p>${evento.mensagem}</p>

                    </div>

                </div>

            `;

        });

    }

    // =====================================================
    // GRÁFICO
    // =====================================================

    function atualizarGraficoHistorico(historico) {

        chart.data.labels = historico.labels;

        chart.data.datasets[0].data = historico.temperatura;
        chart.data.datasets[1].data = historico.corrente;
        chart.data.datasets[2].data = historico.rpm;

        chart.update();

    }

    // =====================================================
    // LOOP PRINCIPAL
    // =====================================================

    async function atualizarSistema() {

        try {

            const respostaEquipamento =
                await fetch(`/api/equipamento/${id}`);

            const equipamento =
                await respostaEquipamento.json();

            const respostaHistorico =
                await fetch(`/api/historico/${id}`);

            const historico =
                await respostaHistorico.json();

            atualizarIA(equipamento);

            atualizarHealth(equipamento);

            atualizarGraficoHistorico(historico);

            atualizarAlarmes(historico);

            await atualizarTimeline();

        }

        catch (erro) {

            console.error(erro);

        }

    }

    atualizarSistema();

    setInterval(atualizarSistema, 3000);

});