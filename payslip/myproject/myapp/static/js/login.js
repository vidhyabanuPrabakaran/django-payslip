document.getElementById("loginForm").addEventListener("submit", (e) => {
    e.preventDefault();
    const email = document.getElementById("email").value.trim();
    const pass = document.getElementById("password").value.trim();

    if (!email || !pass) {
        alert("Please fill all fields");
        return;
    }
    // Save user login in localStorage for demo
    localStorage.setItem("user", email);
    window.location.href = "/dashboard";
});
