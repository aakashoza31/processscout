import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 10.0
INNER_MARGIN = 5.0
POCKET_DEPTH = BASE_THICKNESS / 2.0
RIB_WIDTH = 8.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = BASE_THICKNESS / 3.0
RIB_OFFSET = 12.0
HOLE_DIAMETER = 6.0
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 4.0
HOLE_OFFSET_X = 15.0
HOLE_OFFSET_Y = 15.0
EDGE_FILLET_RADIUS = 2.0

inner_length = BASE_LENGTH - 2 * INNER_MARGIN
inner_width = BASE_WIDTH - 2 * INNER_MARGIN
rib_x = BASE_LENGTH / 2 - RIB_OFFSET
rib_y = BASE_WIDTH / 2 - RIB_OFFSET
hole_x = BASE_LENGTH / 2 - HOLE_OFFSET_X
hole_y = BASE_WIDTH / 2 - HOLE_OFFSET_Y

plate = s3d.extrude("BasePlate", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=EDGE_FILLET_RADIUS), BASE_THICKNESS)
s3d.pocket(plate, s3d.rect(inner_length, inner_width), depth=POCKET_DEPTH, on=plate.face("top"))
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(2, 2, 2 * rib_x, 2 * rib_y), z=-RIB_HEIGHT)
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * hole_x, 2 * hole_y), cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))