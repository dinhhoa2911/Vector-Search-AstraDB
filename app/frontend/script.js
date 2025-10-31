const API_URL = "http://127.0.0.1:8000/customers";


document.addEventListener("DOMContentLoaded", () => {
  // Nếu chưa login thì quay lại login.html
  if (localStorage.getItem("isLoggedIn") !== "true") {
    window.location.href = "login.html";
    return;
  }

  // Nếu đã login thì load dữ liệu
  loadCustomers();
});


// Load danh sách customers khi mở trang
document.addEventListener("DOMContentLoaded", loadCustomers);

// Lấy form
const form = document.getElementById("customerForm");
form.addEventListener("submit", saveCustomer);

async function loadCustomers() {
  const res = await fetch(API_URL);
  const customers = await res.json();
  const tbody = document.querySelector("#customerTable tbody");
  tbody.innerHTML = "";

  customers.forEach(c => {
    const row = document.createElement("tr");
    row.innerHTML = `
      <td>${c.customerNumber}</td>
      <td>${c.customerName}</td>
      <td>${c.contactFirstName} ${c.contactLastName}</td>
      <td>${c.phone}</td>
      <td>${c.city}</td>
      <td>${c.country}</td>
      <td>${c.creditLimit}</td>
      <td>
        <button onclick="editCustomer(${c.customerNumber})">Edit</button>
        <button onclick="deleteCustomer(${c.customerNumber})">Delete</button>
      </td>
    `;
    tbody.appendChild(row);
  });
}

async function saveCustomer(e) {
    e.preventDefault();
  
    const customerNumber = document.getElementById("customerNumber").value || Date.now(); // sinh ID tạm
  
    const customer = {
      customerNumber: parseInt(customerNumber),
      customerName: document.getElementById("customerName").value,
      contactLastName: document.getElementById("contactLastName").value,
      contactFirstName: document.getElementById("contactFirstName").value,
      phone: document.getElementById("phone").value,
      addressLine1: "N/A",       // thêm mặc định
      addressLine2: null,
      city: document.getElementById("city").value,
      state: null,
      postalCode: "00000",       // thêm mặc định
      country: document.getElementById("country").value,
      salesRepEmployeeNumber: null,
      creditLimit: parseFloat(document.getElementById("creditLimit").value)
    };
  
    if (document.getElementById("customerNumber").value) {
      // update
      await fetch(`${API_URL}/${customer.customerNumber}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(customer)
      });
    } else {
      // create
      await fetch(`${API_URL}/`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(customer)
      });
    }
  
    form.reset();
    loadCustomers();
}

async function editCustomer(id) {
  const res = await fetch(`${API_URL}/${id}`);
  const c = await res.json();

  document.getElementById("customerNumber").value = c.customerNumber;
  document.getElementById("customerName").value = c.customerName;
  document.getElementById("contactLastName").value = c.contactLastName;
  document.getElementById("contactFirstName").value = c.contactFirstName;
  document.getElementById("phone").value = c.phone;
  document.getElementById("city").value = c.city;
  document.getElementById("country").value = c.country;
  document.getElementById("creditLimit").value = c.creditLimit;
}

async function deleteCustomer(id) {
  if (!confirm("Bạn có chắc muốn xoá customer này?")) return;
  await fetch(`${API_URL}/${id}`, { method: "DELETE" });
  loadCustomers();
}
