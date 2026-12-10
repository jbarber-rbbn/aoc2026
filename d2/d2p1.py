#file = open("d2/d2-input-sample.txt", "r", encoding="utf-8")
file = open("d2/d2-input.txt", "r", encoding="utf-8")

list_of_chars = list(file.readline().strip())
#print(list_of_chars)

waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
robot_position = 0 # index of waypoints - 0
robot_previous_waypoint = None
distance_travelled_total = 0 # - 6


# Loop for the entire program (input file)
for index, char in enumerate(list_of_chars): # roygbv - 1, o

    robot_step_counter = 0
    # increment the robot_step_counter until I hit my desired waypoint letter
    while(True):
        if index == 0 and char == 'r':
            # Case - we start on r and need to move to the next r
            robot_step_counter += 6
            robot_position = 0
            distance_travelled_total = robot_step_counter
            break
        else:
            if waypoints[robot_position] != char:
                robot_previous_waypoint = waypoints[robot_position] # before moving record where the robot was
                robot_position += 1
                robot_step_counter += 1
                if robot_position > 5:
                    robot_position = 0
            else: # Robot has reached the next waypoint
                if char == robot_previous_waypoint: # Ensure robot is not where it was (robot needs to keep moving)
                    robot_step_counter += 6
                    # I can leave the robot where it is on the waypoints list..
                    distance_travelled_total += robot_step_counter
                    break
                else: # Robot is at the waypoint AND it's NOT the same waypoint as the previous one
                    robot_previous_waypoint = waypoints[robot_position] # before moving record where the robot was
                    distance_travelled_total += robot_step_counter
                    break
print(distance_travelled_total)