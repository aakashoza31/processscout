import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 8.0
SLOT_LENGTH = 60.0
SLOT_WIDTH = 10.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 10.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_SPACING = 12.0
COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_DEPTH = 2.0
EDGE_CHAMFER = 1.0
plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
cutout = s3d.at(s3d.box("cutout", PLATE_LENGTH / 8, PLATE_WIDTH / 2, PLATE_THICKNESS), x=-PLATE_LENGTH / 4)
s3d.cut(plate, cutout)
s3d.chamfer(plate, EDGE_CHAMFER, edges="top")
slot = s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, PLATE_THICKNESS)
s3d.cut(plate, slot)
s3d.fillet(plate, FILLET_RADIUS, edges="side")
hole_frames = s3d.grid(2, 2, PLATE_LENGTH - 2 * HOLE_OFFSET, PLATE_WIDTH - 2 * HOLE_OFFSET)
s3d.hole(plate, HOLE_DIAMETER, on=hole_frames)
s3d.hole(plate, HOLE_DIAMETER, on=hole_frames, depth=COUNTERSINK_DEPTH, csk=(COUNTERSINK_DIAMETER, 90))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(5, 1, RIB_SPACING).move(x=-RIB_SPACING / 2, y=-PLATE_WIDTH / 2 + HOLE_OFFSET))
s3d.join(plate, ribs)