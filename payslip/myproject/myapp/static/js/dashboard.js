document.addEventListener("DOMContentLoaded", () => {
    const user = localStorage.getItem("user");
    if (user) {
        document.getElementById("welcomeMsg").innerText = `Welcome, ${user}`;
    }
});
