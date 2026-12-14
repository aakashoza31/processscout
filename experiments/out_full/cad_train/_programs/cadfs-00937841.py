import sand3d as s3d

FLANGE_RADIUS = 75.0
NECK_RADIUS = 35.0
BORE_RADIUS = 8.5
SEGMENT_LENGTH = 20.0
FILLET_RADIUS = 5.0

body = s3d.cylinder("lower flange", 2 * FLANGE_RADIUS, SEGMENT_LENGTH)
neck = s3d.at(s3d.cylinder("neck", 2 * NECK_RADIUS, SEGMENT_LENGTH), z=SEGMENT_LENGTH)
upper = s3d.at(s3d.cylinder("upper flange", 2 * FLANGE_RADIUS, SEGMENT_LENGTH), z=2 * SEGMENT_LENGTH)
s3d.join(body, neck, upper)
s3d.hole(body, 2 * BORE_RADIUS, depth=3 * SEGMENT_LENGTH)
s3d.fillet(body, FILLET_RADIUS, edges="bottom")
s3d.fillet(body, FILLET_RADIUS, edges="top")