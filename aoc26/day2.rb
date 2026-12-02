colors = {
  "r" => 0,
  "o" => 1,
  "y" => 2,
  "g" => 3,
  "b" => 4,
  "v" => 5
}

histogram = {
  "r" => 0,
  "o" => 0,
  "y" => 0,
  "g" => 0,
  "b" => 0,
  "v" => 0
}

def distance(colors, from, to)
  if colors[from] < colors[to]
    return colors[to] - colors[from]
  end
    
  return colors.size - colors[from]+colors[to]
end

def max_distance(histogram, colors, current)
  max = 0
  max_color = current
  histogram.each do |color, value|
    dist = distance(colors, current, color)
    if value > 0 && dist > max
      max = dist
      max_color = color 
    end
  end
    
  return max, max_color
end

# Part 1
current = "r"
sum = 0

path = File.read("input.txt")
path.strip.each_char do |waypoint|
  histogram[waypoint] += 1
  sum += distance(colors, current, waypoint)
  current = waypoint
end

puts "Part 1: #{sum}"

sum = 0
# Part 2
current = "r"
path.length.times do ||
  max_distance, max_color = max_distance(histogram, colors, current)
  histogram[max_color] -= 1
  sum += max_distance
  current = max_color
end

puts "Part 2: #{sum}"