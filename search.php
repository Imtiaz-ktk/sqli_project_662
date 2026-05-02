<?php
include "security.php";

$conn = new mysqli("localhost", "root", "", "sqli_db");

if (isset($_GET['search'])) {

   $search = $_GET['search'];

   // 🔥 Firewall check (BLOCK SQLi BEFORE QUERY)
   waf($search);

   // ❌ Vulnerable query (for your project demo)
   $query = "SELECT * FROM users WHERE username LIKE '%$search%'";

   $result = $conn->query($query);

   while ($row = $result->fetch_assoc()) {
       echo $row['username'] . " - " . $row['password'] . "<br>";
   }
}
?>

<!-- SEARCH FORM -->
<form method="GET">
   <h2>Search Page</h2>
   <input type="text" name="search" placeholder="Search username">
   <button type="submit">Search</button>
</form>