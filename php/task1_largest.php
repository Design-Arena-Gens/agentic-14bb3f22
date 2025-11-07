<?php
/**
 * Task 1: Largest of three numbers using nested if statements.
 *
 * This script evaluates three predefined integers and determines the largest value
 * exclusively through nested conditional branches, satisfying the task requirement.
 */

$numbers = [45, 99, 27];

$a = $numbers[0];
$b = $numbers[1];
$c = $numbers[2];
$largest = $a;

if ($a >= $b) {
    if ($a >= $c) {
        $largest = $a;
    } else {
        $largest = $c;
    }
} else {
    if ($b >= $c) {
        $largest = $b;
    } else {
        $largest = $c;
    }
}

echo "Input numbers: " . implode(', ', $numbers) . PHP_EOL;
echo "Largest number: {$largest}" . PHP_EOL;
