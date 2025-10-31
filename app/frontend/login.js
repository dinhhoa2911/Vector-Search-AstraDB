const API_URL = "http://127.0.0.1:8000/login";

document.getElementById("loginForm").addEventListener("submit", async (e) => {
  e.preventDefault();

  const uri = document.getElementById("uri").value;
  const user = document.getElementById("user").value;
  const password = document.getElementById("password").value;
  const database = document.getElementById("database").value;

  try {
    const res = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ uri, user, password, database })
    });

    const data = await res.json();

    if (res.ok) {
      // ✅ Lưu trạng thái login vào localStorage
      localStorage.setItem("isLoggedIn", "true");

      // ✅ Chuyển hướng sang index.html
      window.location.href = "index.html";
    } else {
      document.getElementById("message").innerText = data.detail;
      document.getElementById("message").style.color = "red";
    }
  } catch (err) {
    document.getElementById("message").innerText = "❌ Lỗi kết nối tới server";
    document.getElementById("message").style.color = "red";
  }
});
