colors = {
  "r" => 0,
  "o" => 1,
  "y" => 2,
  "g" => 3,
  "b" => 4,
  "v" => 5
}

current = "r"
sum = 0

path = File.read("input.txt")
path.strip.each_char do |waypoint|
  puts "#{current} -> #{waypoint}" 
  if colors[current] < colors[waypoint]
    sum += colors[waypoint] - colors[current]
  else
    sum += colors.size - colors[current]+colors[waypoint]
  end
  current = waypoint
end

puts sum