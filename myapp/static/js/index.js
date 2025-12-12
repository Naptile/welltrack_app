/*************************************************
 * THEME TOGGLE (Dark / Light)
 *************************************************/
(function () {
  const root = document.documentElement;
  const toggleBtn = document.getElementById("themeToggle");
  if (!toggleBtn) return;

  const stored = localStorage.getItem("gh_theme");

  function applyTheme(theme) {
    if (theme === "dark") {
      root.classList.add("dark");
      toggleBtn.textContent = "☀️";
      toggleBtn.setAttribute("aria-pressed", "true");

      const gBtn = document.getElementById("googleSignUp");
      const ghBtn = document.getElementById("githubSignUp");
      if (gBtn) gBtn.setAttribute("color", "white");
      if (ghBtn) ghBtn.setAttribute("color", "white");
    } else {
      root.classList.remove("dark");
      toggleBtn.textContent = "🌙";
      toggleBtn.setAttribute("aria-pressed", "false");
    }

    localStorage.setItem("gh_theme", theme);
  }

  // Initial load
  if (stored) {
    applyTheme(stored);
  } else {
    const prefersDark =
      window.matchMedia &&
      window.matchMedia("(prefers-color-scheme: dark)").matches;
    applyTheme(prefersDark ? "dark" : "light");
  }

  // Toggle on click
  toggleBtn.addEventListener("click", () => {
    const isDark = root.classList.contains("dark");
    applyTheme(isDark ? "light" : "dark");
  });
})();

/*************************************************
 * PASSWORD VISIBILITY TOGGLE
 *************************************************/
document.querySelectorAll(".toggle-eye").forEach((btn) => {
  btn.addEventListener("click", () => {
    const target = document.getElementById(btn.dataset.target);
    if (!target) return;

    const showing = target.type === "password";
    target.type = showing ? "text" : "password";
    btn.setAttribute("aria-label", showing ? "Hide password" : "Show password");
    btn.textContent = showing ? "🙈" : "👁️";
  });
});

/*************************************************
 * SIGNUP FORM VALIDATION
 *************************************************/
const signupForm = document.getElementById("signupForm");

if (signupForm) {
  const fullname = document.getElementById("fullname");
  const email = document.getElementById("email");
  const password = document.getElementById("password");
  const confirmPassword = document.getElementById("confirmPassword");

  const errFull = document.getElementById("err-fullname");
  const errEmail = document.getElementById("err-email");
  const errPass = document.getElementById("err-password");
  const errConfirm = document.getElementById("err-confirm");
  const successBox = document.getElementById("successBox");
  const submitBtn = document.getElementById("submitBtn");

  function isEmailValid(email) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
  }

  function clearErrors() {
    [errFull, errEmail, errPass, errConfirm].forEach((el) =>
      el.classList.remove("show")
    );
  }

  function validateSignup() {
    let valid = true;
    clearErrors();

    if (!fullname.value.trim()) {
      errFull.classList.add("show");
      valid = false;
    }

    if (!isEmailValid(email.value.trim())) {
      errEmail.classList.add("show");
      valid = false;
    }

    if (!password.value || password.value.length < 8) {
      errPass.classList.add("show");
      valid = false;
    }

    if (password.value !== confirmPassword.value) {
      errConfirm.classList.add("show");
      valid = false;
    }

    return valid;
  }

  // Live validation
  fullname.addEventListener("input", () => {
    if (fullname.value.trim()) errFull.classList.remove("show");
  });

  email.addEventListener("input", () => {
    if (isEmailValid(email.value)) errEmail.classList.remove("show");
  });

  password.addEventListener("input", () => {
    if (password.value.length >= 8) errPass.classList.remove("show");
    if (password.value === confirmPassword.value) errConfirm.classList.remove("show");
  });

  confirmPassword.addEventListener("input", () => {
    if (confirmPassword.value === password.value) errConfirm.classList.remove("show");
  });

  // Submit handling
  // signupForm.addEventListener("submit", (e) => {
  //   e.preventDefault();
  //   successBox.classList.remove("show");

  //   if (!validateSignup()) {
  //     // Focus first error field
  //     const firstErr = [errFull, errEmail, errPass, errConfirm].find((el) =>
  //       el.classList.contains("show")
  //     );
  //     if (firstErr) {
  //       const map = {
  //         "err-fullname": fullname,
  //         "err-email": email,
  //         "err-password": password,
  //         "err-confirm": confirmPassword,
  //       };
  //       map[firstErr.id]?.focus();
  //     }
  //     return;
  //   }

    // Demo: simulate network request
    // submitBtn.disabled = true;
    // submitBtn.textContent = "Creating...";
    // setTimeout(() => {
    //   submitBtn.disabled = false;
    //   submitBtn.textContent = "Sign Up";
    //   successBox.classList.add("show");
    //   signupForm.reset();
    // }, 900);
  // });
}

/*************************************************
 * RESPONSIVE HERO ACCESSIBILITY
 *************************************************/
function updateHeroVisibility() {
  const hero = document.querySelector(".hero");
  if (!hero) return;
  hero.setAttribute("aria-hidden", window.innerWidth <= 900 ? "true" : "false");
}

window.addEventListener("resize", updateHeroVisibility);
updateHeroVisibility();
