document.getElementById("form").addEventListener("submit", function(event) {
    event.preventDefault();

    alert("Заявка успешно создана!");

    this.reset();
});
