<?php
$conn = new mysqli("localhost", "root", "", "sqli_db");

if ($conn->connect_error) {
    die("Database connection failed");
}

if (isset($_GET['search'])) {

    $search = $_GET['search'];

    // Optional: basic sanitization (not for SQLi protection, just cleanup)
    $search = trim($search);

    // 🔐 Secure query using prepared statement
    $stmt = $conn->prepare("SELECT username, password FROM users WHERE username LIKE ?");
    
    // Add wildcards safely
    $likeSearch = "%" . $search . "%";

    $stmt->bind_param("s", $likeSearch);
    $stmt->execute();

    $result = $stmt->get_result();

    while ($row = $result->fetch_assoc()) {
        echo htmlspecialchars($row['username']) . " - " . 
             htmlspecialchars($row['password']) . "<br>";
    }

    $stmt->close();
}
?>

<!-- SEARCH FORM -->
<form method="GET">
   <h2>Search Page</h2>
   <input type="text" name="search" placeholder="Search username" required>
   <button type="submit">Search</button>
</form>