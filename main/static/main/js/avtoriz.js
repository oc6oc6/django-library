document.getElementById("form").addEventListener("submit", function(event) {
    event.preventDefault();

    const login = document.getElementById("login").value;
    const password = document.getElementById("password").value;

    // // Вход администратора
    // if (login == "Admin" && password == "KorokNET") {
    //     alert("Вы вошли как администратор!");
    //     sessionStorage.setItem("admin", "yes");
    //     window.location.href = "admin.html";
    // }

    // Проверка обычного пользователя
    // else 
    if (/^[A-Za-z0-9]{6,}$/.test(login) && password.length >= 8) {
        alert("Вы успешно вошли!");
        sessionStorage.setItem("admin", "no");
        sessionStorage.setItem("login", login);
        window.location.href = "zayavka.html";
    }

    else {
        alert("Проверьте правильность логина и пароля!");
    }
});