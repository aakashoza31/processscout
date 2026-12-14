import sand3d as s3d
OUTER_RADIUS = 20
WALL_THICKNESS = 2
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
TUBE_HEIGHT = 20
BASE_Z = 0
LUG_INNER_RADIUS = 13
LUG_OUTER_RADIUS = 27
LUG_HALF_WIDTH = 3.5
LUG_HEIGHT = 10
LUG_CORNER_RADIUS = 3.1
HOLE_RADIUS = 3 / 2
HOLE_CENTER_RADIUS = 23
body = s3d.tube("tube", OUTER_RADIUS * 2, INNER_RADIUS * 2, TUBE_HEIGHT)
lug_profile = s3d.rect(LUG_OUTER_RADIUS - LUG_INNER_RADIUS, LUG_HALF_WIDTH * 2, r=LUG_CORNER_RADIUS)
lug = s3d.extrude("lug", lug_profile, LUG_HEIGHT)
lugs = [s3d.transform(s3d.at(s3d.copy(lug), x=(LUG_INNER_RADIUS + LUG_OUTER_RADIUS) / 2), rz=angle) for angle in (0, 90, 180, 270)]
s3d.delete(lug)
body = s3d.join(body, lugs)
s3d.hole(body, HOLE_RADIUS * 2, on=s3d.ring(4, HOLE_CENTER_RADIUS))