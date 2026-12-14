import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 30.0
PLATE_THICKNESS = 4.0
SLOT_LENGTH = 55.0
SLOT_WIDTH = 6.0
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 6.5
CBORE_DEPTH = 2.5
HOLE_SPACING = 22.0
EDGE_CHAMFER = 0.8
RIB_THICKNESS = 2.0
RIB_HEIGHT = 2.5
RIB_OFFSET = 5.0

plate = s3d.box("result", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
slot = s3d.at(s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, PLATE_THICKNESS * 3), z=-PLATE_THICKNESS)
s3d.cut(plate, slot)
s3d.pocket(plate, s3d.circle(CBORE_DIAMETER), depth=CBORE_DEPTH, on=plate.face("bottom").move(x=-HOLE_SPACING))
s3d.pocket(plate, s3d.circle(CBORE_DIAMETER), depth=CBORE_DEPTH, on=plate.face("bottom"))
s3d.pocket(plate, s3d.circle(CBORE_DIAMETER), depth=CBORE_DEPTH, on=plate.face("bottom").move(x=HOLE_SPACING))
s3d.chamfer(plate, EDGE_CHAMFER, angle=45)
rib_x = PLATE_WIDTH / 2 - RIB_OFFSET - RIB_THICKNESS / 2
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, PLATE_THICKNESS), on=s3d.grid(2, 1, 2 * rib_x), z=PLATE_THICKNESS / 2)
s3d.join(plate, ribs)