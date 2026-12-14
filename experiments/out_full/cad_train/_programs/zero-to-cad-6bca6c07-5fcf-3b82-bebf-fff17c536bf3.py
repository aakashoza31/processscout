import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 8.0
FILLET_RADIUS = 1.5
CHAMFER_DIST = 0.8
CENTRAL_HOLE_DIA = 30.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 30.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 20.0
RIB_OFFSET = 12.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 25.0
SLOT_OFFSET_Y = 15.0

plate = s3d.box("WallMountIsolator", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DIST, edges="side", angle=20)
s3d.hole(plate, CENTRAL_HOLE_DIA)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(3, 1, MOUNT_HOLE_SPACING))
slot = s3d.at(s3d.extrude("slot_cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PLATE_THICKNESS + 2), y=SLOT_OFFSET_Y, z=-1)
s3d.cut(plate, slot)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, PLATE_THICKNESS / 2), y=-RIB_HEIGHT / 2, z=0)
ribs = s3d.at(rib, on=[s3d.Frame((-RIB_OFFSET, 0, 0)), s3d.Frame((RIB_OFFSET, 0, 0))])
s3d.join(plate, ribs)