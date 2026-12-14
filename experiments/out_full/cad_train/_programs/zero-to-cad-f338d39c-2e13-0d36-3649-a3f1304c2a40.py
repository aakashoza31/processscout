import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 6.0
FILLET_RADIUS = 4.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 4.0
HOLE_CIRCLE_RADIUS = 20.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = PLATE_WIDTH * 0.85
RIB_HEIGHT = 2.0
RIB_WIDTH = 8.0
RIB_SPACING = 15.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 10.0

plate = s3d.at(s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=FILLET_RADIUS), PLATE_THICKNESS), z=2)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(8, HOLE_CIRCLE_RADIUS).move(z=8), depth=PLATE_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET, PLATE_DEPTH - 2 * MOUNT_HOLE_OFFSET).move(z=8), depth=PLATE_THICKNESS)
s3d.cut(plate, s3d.at(s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS), z=2))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, PLATE_DEPTH - 2 * MOUNT_HOLE_OFFSET, RIB_HEIGHT), x=0, z=0)
ribs2 = s3d.at(s3d.copy(ribs), x=RIB_SPACING)
ribs3 = s3d.at(s3d.copy(ribs), x=-RIB_SPACING)
s3d.join(plate, ribs, ribs2, ribs3)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")