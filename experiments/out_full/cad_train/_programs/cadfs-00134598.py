import sand3d as s3d

WIDTH = 12.5
LENGTH = 30.0
BASE_DEPTH = 5.0
RAIL_HEIGHT = 10.0
CORNER_RADIUS = 1.0
LEFT_RAIL = 4.0
GAP = 4.5

profile = s3d.poly([(-WIDTH / 2, 0), (WIDTH / 2, 0), (WIDTH / 2, BASE_DEPTH + RAIL_HEIGHT), (WIDTH / 2 - LEFT_RAIL, BASE_DEPTH + RAIL_HEIGHT), (WIDTH / 2 - LEFT_RAIL, BASE_DEPTH), (-WIDTH / 2 + LEFT_RAIL, BASE_DEPTH), (-WIDTH / 2 + LEFT_RAIL, BASE_DEPTH + RAIL_HEIGHT), (-WIDTH / 2, BASE_DEPTH + RAIL_HEIGHT)])
channel = s3d.extrude("Channel", profile, LENGTH)
channel = s3d.at(channel, x=0, y=0, z=0, rx=90)
s3d.fillet(channel, CORNER_RADIUS, edges="all")