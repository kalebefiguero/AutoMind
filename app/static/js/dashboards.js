document.addEventListener("DOMContentLoaded", () => {

    const ctx = document.getElementById("equipmentChart");

    if (!ctx) return;

    new Chart(ctx, {

        type: "line",

        data: {

            labels: [

                "08:00",
                "09:00",
                "10:00",
                "11:00",
                "12:00",
                "13:00",
                "14:00"

            ],

            datasets: [

                {

                    label: "Corrente do Motor (A)",

                    data: [

                        65,
                        72,
                        70,
                        75,
                        74,
                        80,
                        78

                    ],

                    borderColor: "#2D8CFF",

                    backgroundColor: "rgba(45,140,255,0.15)",

                    fill: true,

                    tension:0.4

                }

            ]

        },

        options: {

            responsive:true,

            maintainAspectRatio:false,

            plugins:{

                legend:{

                    labels:{

                        color:"#FFFFFF"

                    }

                }

            },

            scales:{

                x:{

                    ticks:{

                        color:"#A0AEC0"

                    },

                    grid:{

                        color:"rgba(255,255,255,.05)"

                    }

                },

                y:{

                    ticks:{

                        color:"#A0AEC0"

                    },

                    grid:{

                        color:"rgba(255,255,255,.05)"

                    }

                }

            }

        }

    });

});