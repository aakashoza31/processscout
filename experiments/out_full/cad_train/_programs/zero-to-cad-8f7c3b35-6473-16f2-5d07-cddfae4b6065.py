import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
FILLET_RADIUS = 0.4
SLOT_LENGTH = 20.0
SLOT_WIDTH = 5.0
SLOT_OFFSET = 10.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 40.0
MOUNT_HOLE_OFFSET = 15.0
CLEARANCE_WIDTH = 15.0
CLEARANCE_HEIGHT = 10.0
CLEARANCE_DEPTH = 3.0
CHAMFER_SIZE = 0.8
CUTTER_EXTRA_DEPTH = PLATE_THICKNESS + RIB_HEIGHT

base = s3d.box("plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
raised = s3d.at(s3d.box("raised_rib", PLATE_WIDTH, PLATE_HEIGHT, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, raised)
recess = s3d.at(s3d.box("rib_inner_recess", PLATE_WIDTH - 2 * RIB_WIDTH, PLATE_HEIGHT - 2 * RIB_WIDTH, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.cut(base, recess)
pocket = s3d.at(s3d.extrude("central_pocket", s3d.rect(POCKET_WIDTH, POCKET_HEIGHT, r=FILLET_RADIUS), CUTTER_EXTRA_DEPTH), z=-RIB_HEIGHT)
s3d.cut(base, pocket)
slots = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_LENGTH, CUTTER_EXTRA_DEPTH), on=[s3d.Frame((-PLATE_WIDTH / 2 + SLOT_OFFSET, 0, 0)), s3d.Frame((PLATE_WIDTH / 2 - SLOT_OFFSET, 0, 0))], z=-RIB_HEIGHT)
s3d.cut(base, slots)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(y=MOUNT_HOLE_OFFSET))
under_rib = s3d.at(s3d.box("underside_rib", POCKET_WIDTH / 2, RIB_WIDTH, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(base, under_rib)
clearance_y = -PLATE_HEIGHT / 2 + CLEARANCE_HEIGHT / 2 + 5
clearance = s3d.at(s3d.box("clearance_recess", CLEARANCE_WIDTH, CLEARANCE_HEIGHT, CLEARANCE_DEPTH), y=clearance_y, z=PLATE_THICKNESS + RIB_HEIGHT - CLEARANCE_DEPTH)
s3d.cut(base, clearance)
s3d.chamfer(base, CHAMFER_SIZE, angle=35)