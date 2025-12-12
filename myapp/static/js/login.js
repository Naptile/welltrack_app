
/*************************************************
 * LOGIN FORM VALIDATION
 *************************************************/
const loginForm = document.getElementById("signinForm");

if (loginForm) {
  const loginEmail = document.getElementById("loginEmail");
  const loginPassword = document.getElementById("loginPassword");
  const errorMsg = document.getElementById("errorMsg");

  loginForm.addEventListener("submit", function (e) {
    e.preventDefault();

    const email = loginEmail.value.trim();
    const password = loginPassword.value.trim();

    if (email === "" || password === "") {
      errorMsg.textContent = "Please fill in all fields.";
      errorMsg.style.display = "block";
      return;
    }

    // Example login logic
    if (email === "test@example.com" && password === "123456") {
      alert("Login successful!");
    } else {
      errorMsg.textContent = "Invalid email or password.";
      errorMsg.style.display = "block";
    }
  });
}