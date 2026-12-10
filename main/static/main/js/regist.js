document.getElementById("form").addEventListener("submit", function(event) {
    event.preventDefault();

    alert("Пользователь успешно создан!");

    this.reset();
});