<?php
include "security.php";
$conn = new mysqli("localhost", "root", "", "sqli_db");

if (isset($_GET['id'])) {
    $id = $_GET['id'];

    // ✅ Apply WAF AFTER checking input exists
    waf($id);

    // ❌ Vulnerable query (blind)
    $query = "SELECT * FROM users WHERE id='$id'";

    $result = $conn->query($query);

    if ($result->num_rows > 0) {
        echo "✅ User exists";
    } else {
        echo "❌ User does not exist";
    }
}
?>
<form method="GET"> <input type="text" name="id" placeholder="Enter user ID"> <button type="submit">Check</button> </form>