import sand3d as s3d

BASE_X = 1488
BASE_Y = 2288
BASE_DEPTH = 18
FOOT_WIDTH = 100
FOOT_DEPTH = 100
FOOT_HEIGHT = 80
RAIL_WIDTH = 100
RAIL_LENGTH = 2300
RAIL_HEIGHT = 18

plate = s3d.box("MainPlate", BASE_X, BASE_Y, BASE_DEPTH)
feet = s3d.at(s3d.box("Support", FOOT_WIDTH, FOOT_DEPTH, FOOT_HEIGHT), on=s3d.grid(3, 5, 700, 550).move(z=-FOOT_HEIGHT))
rails = s3d.at(s3d.box("UndersideRail", RAIL_WIDTH, RAIL_LENGTH, RAIL_HEIGHT), on=s3d.grid(3, 1, 700).move(z=-(FOOT_HEIGHT + RAIL_HEIGHT)))
s3d.join(plate, feet, rails)