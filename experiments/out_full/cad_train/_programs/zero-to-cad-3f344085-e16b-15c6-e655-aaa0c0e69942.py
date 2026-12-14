import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 10.0
PERIMETER_CHAMFER = 1.0
POCKET_LENGTH = 40.0
POCKET_WIDTH = 40.0
POCKET_DEPTH = 5.0
INSERT_HOLE_DIAMETER = 6.0
INSERT_COUNTERBORE_DIAMETER = 10.0
INSERT_COUNTERBORE_DEPTH = 3.0
INSERT_OFFSET = 15.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0
RIB_LENGTH = 20.0
RIB_SPACING = 30.0

rib_offset = PLATE_WIDTH / 2 - RIB_SPACING / 2
corner_x = PLATE_LENGTH / 2 - INSERT_OFFSET
corner_y = PLATE_WIDTH / 2 - INSERT_OFFSET

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=PERIMETER_CHAMFER), PLATE_THICKNESS)
ribs = [
    s3d.at(s3d.extrude("rib", s3d.rect(RIB_LENGTH, RIB_THICKNESS, chamfer=PERIMETER_CHAMFER), RIB_HEIGHT), y=rib_offset, z=PLATE_THICKNESS),
    s3d.at(s3d.extrude("rib", s3d.rect(RIB_LENGTH, RIB_THICKNESS, chamfer=PERIMETER_CHAMFER), RIB_HEIGHT), y=-rib_offset, z=PLATE_THICKNESS),
    s3d.at(s3d.extrude("rib", s3d.rect(RIB_THICKNESS, RIB_LENGTH, chamfer=PERIMETER_CHAMFER), RIB_HEIGHT), x=rib_offset, z=PLATE_THICKNESS),
    s3d.at(s3d.extrude("rib", s3d.rect(RIB_THICKNESS, RIB_LENGTH, chamfer=PERIMETER_CHAMFER), RIB_HEIGHT), x=-rib_offset, z=PLATE_THICKNESS),
]
s3d.join(plate, ribs)
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=plate.face("top"))
s3d.hole(plate, INSERT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * corner_x, 2 * corner_y).move(x=0, y=0), cbore=(INSERT_COUNTERBORE_DIAMETER, INSERT_COUNTERBORE_DEPTH))