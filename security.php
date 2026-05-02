<?php
function waf($input) {
    $patterns = [
        '/union/i',
        '/select/i',
        '/drop/i',
        '/insert/i',
        '/delete/i',
        '/update/i',
	'/sleep/',
        '/--/',
        '/or\s+1=1/i'
    ];

    foreach ($patterns as $pattern) {
        if (preg_match($pattern, $input)) {
            die("🚫 Blocked by Firewall");
        }
    }
}
?>