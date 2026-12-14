import sand3d as s3d

NECK_LENGTH = 80.0
BASE_RADIUS = 12.0
TOP_RADIUS = 6.0
STEPS = 8
COLLAR_HEIGHT = 8.0
COLLAR_OUTER_RADIUS = BASE_RADIUS
COLLAR_INNER_RADIUS = 9.0
VENT_HOLE_DIAMETER = 4.0
VENT_HOLE_OFFSET_FROM_TOP = 20.0

neck = s3d.loft("Neck", s3d.at(s3d.circle(BASE_RADIUS * 2), z=0), s3d.at(s3d.circle(22.5), z=10), s3d.at(s3d.circle(21), z=30), s3d.at(s3d.circle(19.5), z=60), s3d.at(s3d.circle(18), z=100), s3d.at(s3d.circle(16.5), z=150), s3d.at(s3d.circle(15), z=210), s3d.at(s3d.circle(13.5), z=280), s3d.at(s3d.circle(TOP_RADIUS * 2), z=360))
collar = s3d.extrude("Collar", s3d.circle(COLLAR_OUTER_RADIUS * 2), COLLAR_HEIGHT)
s3d.hole(collar, COLLAR_INNER_RADIUS * 2)
collar = s3d.at(collar, z=NECK_LENGTH - COLLAR_HEIGHT)
s3d.join(neck, collar)
s3d.hole(neck, VENT_HOLE_DIAMETER, depth=NECK_LENGTH + COLLAR_HEIGHT, on=(0, 0, 340))