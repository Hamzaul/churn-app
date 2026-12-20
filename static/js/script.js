document.addEventListener("DOMContentLoaded", () => {
    const sliders = [
        {
            id: "tenure",
            output: "tenure-value",
            decimals: 0,
            suffix: ""
        },
        {
            id: "monthly",
            output: "monthly-value",
            decimals: 2,
            suffix: ""
        },
        {
            id: "total",
            output: "total-value",
            decimals: 2,
            suffix: ""
        }
    ];

    sliders.forEach((item) => {

        const slider = document.getElementById(item.id);
        const output = document.getElementById(item.output);

        if (!slider || !output) return;

        function updateSlider() {

            const value = Number(slider.value);

            // Update displayed value
            output.textContent = value.toFixed(item.decimals);

            // Calculate slider progress
            const min = Number(slider.min);
            const max = Number(slider.max);

            const progress =
                ((value - min) / (max - min)) * 100;

            // Update track appearance
            slider.style.background = `
                linear-gradient(
                    to right,
                    #1c2d50 ${progress}%,
                    #dedbd2 ${progress}%
                )
            `;
        }

        slider.addEventListener("input", updateSlider);

        // Initialize values on page load
        updateSlider();
    });


    const form = document.getElementById("churn-form");

    if (form) {

        form.addEventListener("submit", () => {

            const button = form.querySelector(".submit-btn");

            if (button) {

                button.disabled = true;

                button.innerHTML = `
                    <span>Analysing Customer Profile...</span>
                    <b>⟳</b>
                `;
            }

        });

    }


    const resultCard = document.querySelector(".gauge");

    if (resultCard) {

        resultCard.style.animation = "fadeIn 0.8s ease";

    }

});