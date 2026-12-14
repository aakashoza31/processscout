import sand3d as s3d

FLANGE_RADIUS = 24.765
COLLAR_OUTER_RADIUS = 15.875
COLLAR_INNER_RADIUS = 12.954
TAB_RADIUS = 6.35
BOLT_HOLE_RADIUS = 1.905
BOLT_CIRCLE_RADIUS = 23.94
PLATE_THICKNESS = 1.5875
COLLAR_HEIGHT = 12.7

plate = s3d.extrude("Flange", s3d.circle(FLANGE_RADIUS * 2), PLATE_THICKNESS)
ears = s3d.at(s3d.cylinder("Mounting ears", TAB_RADIUS * 2, PLATE_THICKNESS), z=0, on=s3d.ring(3, BOLT_CIRCLE_RADIUS, start=90))
s3d.join(plate, ears)
collar = s3d.at(s3d.cylinder("Collar", COLLAR_OUTER_RADIUS * 2, COLLAR_HEIGHT - PLATE_THICKNESS), z=PLATE_THICKNESS)
s3d.join(plate, collar)
s3d.hole(plate, COLLAR_INNER_RADIUS * 2, depth=COLLAR_HEIGHT)
s3d.hole(plate, BOLT_HOLE_RADIUS * 2, on=s3d.ring(3, BOLT_CIRCLE_RADIUS, start=90))