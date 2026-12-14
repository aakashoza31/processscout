import sand3d as s3d

BASE_LENGTH = 168.91
BASE_WIDTH = 127.0
BASE_HEIGHT = 12.7
RAIL_LENGTH = 101.6
RAIL_WIDTH = 6.35
RAIL_HEIGHT = 12.7
RAIL_OFFSET = 68.58
HOLE_RADIUS = 45.84
HOLE_DEPTH = 25.4

part = s3d.box("Part", BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT)
rails = s3d.at(s3d.box("Rail", RAIL_WIDTH, RAIL_LENGTH, RAIL_HEIGHT), x=RAIL_OFFSET, z=BASE_HEIGHT)
other_rail = s3d.transform(s3d.copy(rails), mirror="x")
s3d.join(part, rails, other_rail)
s3d.hole(part, HOLE_RADIUS * 2, depth=HOLE_DEPTH)