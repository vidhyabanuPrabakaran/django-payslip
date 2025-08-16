document.addEventListener("DOMContentLoaded", () => {
    const data = JSON.parse(localStorage.getItem("payrollData"));
    if (data) {
        document.getElementById("ovName").innerText = data.name;
        document.getElementById("ovSalary").innerText = data.salary;
        document.getElementById("ovBonus").innerText = data.bonus;
    }
});
