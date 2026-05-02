<?php
$conn = new mysqli("localhost", "root", "", "sqli_db");

if ($conn->connect_error) {
    die("Database connection failed");
}

if (isset($_POST['login'])) {

    $username = $_POST['username'];
    $password = $_POST['password'];

    // ✅ SQL Injection protection (prepared statement)
    $stmt = $conn->prepare("SELECT password FROM users WHERE username = ?");
    $stmt->bind_param("s", $username);
    $stmt->execute();

    $result = $stmt->get_result();

    if ($result->num_rows === 1) {

        $row = $result->fetch_assoc();

        // ✅ Secure password check
        if (password_verify($password, $row['password'])) {
            echo "Login Successful!";
        } else {
            echo "Invalid Login";
        }

    } else {
        echo "Invalid Login";
    }

    $stmt->close();
}
?>

<form method="POST">
    <h2>Login Page</h2>
    <input type="text" name="username" placeholder="Username" required><br><br>
    <input type="password" name="password" placeholder="Password" required><br><br>
    <button type="submit" name="login">Login</button>
</form>