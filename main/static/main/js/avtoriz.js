document.getElementById("form").addEventListener("submit", function(event) {
    event.preventDefault();

    const login = document.getElementById("login").value;
    const password = document.getElementById("password").value;

    if (login === "Admin" && password === "KorokNET") {
        alert("Вы вошли как администратор!");
        sessionStorage.setItem("admin", "yes");
        window.location.href = "/adminka/";
    }
    else if (/^[A-Za-z0-9]{6,}$/.test(login) && password.length >= 8) {
        alert("Вы успешно вошли!");
        sessionStorage.setItem("admin", "no");
        sessionStorage.setItem("login", login);
        document.cookie = `login=${encodeURIComponent(login)}; path=/`;
        window.location.href = "/zayavka/";
    }

    else {
        alert("Проверьте правильность логина и пароля!");
    }
});