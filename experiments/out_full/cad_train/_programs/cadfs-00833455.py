import sand3d as s3d
THICKNESS = 1.5
SKETCH_OFFSET = 25.0
MOUNTING_CIRCLE_RADIUS = 19.5
MOUNTING_HOLE_RADIUS = 1.75
LUG_RADIUS = 4.0
PLATE_RADIUS = 17.5
plate = s3d.extrude("plate", s3d.circle(PLATE_RADIUS * 2), THICKNESS)
lugs = s3d.at(s3d.cylinder("lug", LUG_RADIUS * 2, THICKNESS), on=s3d.ring(3, MOUNTING_CIRCLE_RADIUS, start=90))
s3d.join(plate, lugs)
s3d.hole(plate, MOUNTING_HOLE_RADIUS * 2, on=s3d.ring(3, MOUNTING_CIRCLE_RADIUS, start=90))
s3d.at(plate, y=-3.025)