import sand3d as s3d

RADIUS = 15.97
EXTRUDE_DEPTH = 25
OFFSET_DISTANCE = 25
HOLE_DIAMETER = 5
HOLE_CENTERS_Y = [-9.19, 9.53]

part = s3d.cylinder("Part", RADIUS * 2, EXTRUDE_DEPTH)
s3d.hole(part, HOLE_DIAMETER, on=HOLE_CENTERS_Y and [(0, y, 0) for y in HOLE_CENTERS_Y])
s3d.at(part, z=OFFSET_DISTANCE)
