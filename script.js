function checkPassword() {

    const password = document.getElementById("password").value;
    let score = 0;

    if (password.length >= 8) {
        score++;
    }

    if (/[A-Z]/.test(password)) {
        score++;
    }

    if (/[a-z]/.test(password)) {
        score++;
    }

    if (/[0-9]/.test(password)) {
        score++;
    }

    if (/[!@#$%^&*(),.?":{}|<>]/.test(password)) {
        score++;
    }

    let result = document.getElementById("result");

    if (score <= 2) {
        result.innerText = "Weak Password";
        result.className = "text-red-400 mt-4 text-lg font-semibold";
    }
    else if (score === 3 || score === 4) {
        result.innerText = "Medium Password";
        result.className = "text-yellow-400 mt-4 text-lg font-semibold";
    }
    else {
        result.innerText = "Strong Password";
        result.className = "text-green-400 mt-4 text-lg font-semibold";
    }
}