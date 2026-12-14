import sand3d as s3d

PLATE_RADIUS = 22.5
PLATE_THICKNESS = 5.0
PLATE_CENTER_X = -22.5
PLATE_CENTER_Y = 22.5
LUG_CENTER_X = -22.5
LUG_CENTER_Y = 47.0
LUG_OUTER_RADIUS = 3.8
LUG_HOLE_RADIUS = 1.9
LUG_THICKNESS = 4.0

plate = s3d.cylinder("Plate", 2 * PLATE_RADIUS, PLATE_THICKNESS)
lug = s3d.cylinder("Lug", 2 * LUG_OUTER_RADIUS, LUG_THICKNESS)
plate_y = -(LUG_CENTER_Y - PLATE_CENTER_Y + LUG_OUTER_RADIUS - PLATE_RADIUS) / 2
lug_y = LUG_CENTER_Y - PLATE_CENTER_Y + plate_y
plate = s3d.at(plate, y=plate_y)
lug = s3d.at(lug, x=0, y=lug_y)
s3d.join(plate, lug)
s3d.hole(plate, 2 * LUG_HOLE_RADIUS, on=(0, lug_y))