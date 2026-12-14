import sand3d as s3d

OUTER_RADIUS = 50.0
PLATE_THICKNESS = 6.0
POCKET_RADIUS = 20.0
POCKET_DEPTH = 4.0
FILLET_RADIUS = 2.0
CLEARANCE_HOLE_DIAMETER = 5.0
HOLE_PATTERN_RADIUS = 35.0
HOLE_COUNT = 6
RIB_WIDTH = 5.0
RIB_HEIGHT = 2.0
RIB_GAP = 5.0

plate = s3d.cylinder("plate", 2 * OUTER_RADIUS, PLATE_THICKNESS)
s3d.pocket(plate, s3d.circle(2 * POCKET_RADIUS), depth=POCKET_DEPTH, on=plate.face("top"))
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_PATTERN_RADIUS))

rib_length = OUTER_RADIUS - POCKET_RADIUS - RIB_GAP
rib_center_offset = OUTER_RADIUS - rib_length / 2
rib = s3d.box("rib", rib_length, RIB_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(4, rib_center_offset))
s3d.join(plate, s3d.at(ribs, z=PLATE_THICKNESS))