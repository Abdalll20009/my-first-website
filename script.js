
const form = document.querySelector("form");

form.addEventListener("submit", function(event) {
    const amount = Number(
        document.querySelector('[name="amount"]').value
    );

    if (amount > 1000) {
        event.preventDefault();
        alert("Please enter a maximum of 1000 numbers!");
    }
});
