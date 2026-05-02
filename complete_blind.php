<?php
$conn = new mysqli("localhost", "root", "", "sqli_db");

if ($conn->connect_error) {
    die("Database connection failed");
}

if (isset($_GET['id'])) {

    $id = $_GET['id'];

    // Optional: ensure it's numeric (extra safety for ID field)
    if (!is_numeric($id)) {
        die("Invalid ID format");
    }

    // 🔐 Secure SQL query using prepared statement
    $stmt = $conn->prepare("SELECT id FROM users WHERE id = ?");
    $stmt->bind_param("i", $id); // "i" = integer
    $stmt->execute();

    $result = $stmt->get_result();

    if ($result->num_rows > 0) {
        echo "✅ User exists";
    } else {
        echo "❌ User does not exist";
    }

    $stmt->close();
}
?>

<form method="GET">
    <input type="text" name="id" placeholder="Enter user ID" required>
    <button type="submit">Check</button>
</form>