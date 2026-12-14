import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 10.0
RECESS_LENGTH = 40.0
RECESS_WIDTH = 40.0
RECESS_DEPTH = 4.0
HOLE_DIAMETER = 4.0
HOLE_RADIUS_FROM_CENTER = 30.0
FILLET_RADIUS = 5.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 2.0
RIB_OFFSET = 5.0
plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(RECESS_LENGTH, RECESS_WIDTH), depth=RECESS_DEPTH, on=plate.face("top"))
rib_length_x = RECESS_LENGTH - 2 * RIB_OFFSET
rib_length_y = RECESS_WIDTH - 2 * RIB_OFFSET
rib_x = s3d.at(s3d.box("HorizontalRib", rib_length_x, RIB_THICKNESS, RIB_HEIGHT), z=PLATE_THICKNESS - RECESS_DEPTH)
rib_y = s3d.at(s3d.box("VerticalRib", RIB_THICKNESS, rib_length_y, RIB_HEIGHT), z=PLATE_THICKNESS - RECESS_DEPTH)
s3d.join(plate, rib_x, rib_y)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(8, HOLE_RADIUS_FROM_CENTER))