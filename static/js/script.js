document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("churn-form");
  if (!form) return;

  form.addEventListener("submit", () => {
    const button = form.querySelector(".submit-btn");
    if (button) {
      button.disabled = true;
      button.textContent = "Calculating...";
    }
  });
});
