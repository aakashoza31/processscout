import sand3d as s3d
OUTER_DIAMETER = 70.0
THICKNESS = 6.0
OFFSET_DISTANCE = 25.0
HOLE_DIAMETER = 11.0
HOLE_DEPTH = 3.0
plate = s3d.cylinder("Part", OUTER_DIAMETER, THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=plate.face("top"))
