file = open("d2/d2-input-sample.txt", "r", encoding="utf-8")
#file = open("d2/d2-input.txt", "r", encoding="utf-8")

list_of_chars = list(file.readline().strip())
print(list_of_chars)

waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
robot_position = 0 # index of waypoints - 0
robot_previous_waypoint = None
distance_travelled_total = 0 # - 6


# Loop for the entire program (input file)
for index, char in enumerate(list_of_chars): # roygbv - 1, o

    counter = 0
    # increment the counter until I hit my desired waypoint letter
    while(True):
        if index == 0 and char == 'r':
            # Case - we start on r and need to move to the next r
            counter += 6
            robot_position = 0
            distance_travelled_total = counter
            break
        else:
            if waypoints[robot_position] != char: #
                robot_previous_waypoint = waypoints[robot_position]
                counter += 1
                robot_position += 1
                if robot_position > 5:
                    robot_position = 0
            else:
                if char == robot_previous_waypoint:
                    counter += 1
                    robot_position +=1
                    if robot_position > 5:
                        robot_position = 0
                else:
                    distance_travelled_total += counter
                robot_previous_waypoint = waypoints[robot_position]
            # I'm missing some exit criteria.. - a little lost in the sauce right now
print(distance_travelled_total)