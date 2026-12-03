<?php
$lines = file("input.txt", FILE_IGNORE_NEW_LINES);

$len = sizeof($lines);

$cnt = 0;

for ($i = 0; $i < $len; $i++) {
    for ($j = 0; $j < $len; $j++) {
        $tile = $lines[$i][$j];

        if ($tile == "#") {
            $x = $i+1;
            $y = $j+1;
            $size = 0;
            while ($x < $len && $y < $len) {
                $size++;

                if ($lines[$x][$y] == "#" && $lines[$x-$size][$y] == "#" && $lines[$x][$y-$size] == "#") {
                    $cnt++;
                }

                $x++;
                $y++;
            }    
        }
    }
}

# Part 1
echo "$cnt\n";
