<?php
/**
 * Task 2: Reverse a string using PHP's built-in strrev function.
 *
 * The script demonstrates reversing a sample phrase while echoing both the original
 * and reversed variants to the console.
 */

$original = "Codex Automation";
$reversed = strrev($original);

echo "Original string: {$original}" . PHP_EOL;
echo "Reversed string: {$reversed}" . PHP_EOL;
