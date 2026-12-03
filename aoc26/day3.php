<?php
$lines = file("input.txt", FILE_IGNORE_NEW_LINES);

$len = sizeof($lines);

$cnt = 0;

# Part 1
for ($i = 0; $i < $len; $i++) {
    for ($j = 0; $j < $len; $j++) {
        $tile = $lines[$i][$j];

        if ($tile != "#") {
            continue;
        }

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

echo "Part 1: $cnt\n";

# Part 2
$cnt = 0;
function in_bounds($size, $x, $y) {
    return (0 <= $x && $x < $size) && (0 <= $y && $y < $size);
}


for ($i = 0; $i < $len; $i++) {
    for ($j = 0; $j < $len; $j++) {
        $tile = $lines[$i][$j];

        if ($tile != "#") {
            continue;
        }

        for ($x = $i+1; $x < $len; $x++) {
            for ($y = $j; $y < $len; $y++) {
                if ($lines[$x][$y] != "#") {
                    continue;
                }
            
                $dx = $x - $i;
                $dy = $y - $j;

                if (!in_bounds($len, $i + $dy, $j - $dx) || !in_bounds($len, $x + $dy, $y - $dx)) {
                    continue;
                }

                if ($lines[$i + $dy][$j - $dx] == "#" && $lines[$x + $dy][$y - $dx] == "#") {
                    $cnt++;
                }
            }
        }
    }
}

# Part 2
echo "Part 2: $cnt\n";
