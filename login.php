<?php
include "security.php";

$conn = new mysqli("localhost", "root", "", "sqli_db");

if (isset($_POST['login'])) {

   $username = $_POST['username'];
   $password = $_POST['password'];

   // 🔥 Firewall check (correct place)
   waf($username);
   waf($password);

   // ❌ INTENTIONALLY VULNERABLE (for project)
   $query = "SELECT * FROM users WHERE username='$username' AND password='$password'";

   $result = $conn->query($query);

   if ($result->num_rows > 0) {
       echo "Login Successful!";
   } else {
       echo "Invalid Login";
   }
}
?>

<form method="POST">
   <h2>Login Page</h2>
   <input type="text" name="username" placeholder="Username"><br><br>
   <input type="password" name="password" placeholder="Password"><br><br>
   <button type="submit" name="login">Login</button>
</form>