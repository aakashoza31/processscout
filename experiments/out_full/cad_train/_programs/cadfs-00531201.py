import sand3d as s3d

WIDTH = 35.0
LENGTH = 25.0
RAIL_WIDTH = 3.0
RAIL_HEIGHT = 5.0
BASE_DEPTH = 3.0

base = s3d.box("Base", WIDTH, LENGTH, BASE_DEPTH)
rails = s3d.at(s3d.box("Rails", RAIL_WIDTH, LENGTH, RAIL_HEIGHT), x=-WIDTH / 2 + RAIL_WIDTH / 2, z=BASE_DEPTH)
center_rail = s3d.at(s3d.box("Center rail", RAIL_WIDTH, LENGTH, RAIL_HEIGHT), z=BASE_DEPTH)
right_rail = s3d.at(s3d.box("Right rail", RAIL_WIDTH, LENGTH, RAIL_HEIGHT), x=WIDTH / 2 - RAIL_WIDTH / 2, z=BASE_DEPTH)
s3d.join(base, rails, center_rail, right_rail)