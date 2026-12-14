import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
WALL_THICKNESS = 5.0
BASE_THICKNESS = 8.0
VENT_SLOT_WIDTH = 8.0
VENT_SLOT_HEIGHT = 4.0
VENT_SLOT_SPACING = 12.0
VENT_ROWS = 4
VENT_COLUMNS = 5
MOUNT_HOLE_DIAMETER = 4.5
MOUNT_CBORE_DIAMETER = 7.0
MOUNT_CBORE_DEPTH = 2.0
MOUNT_EDGE_CLEARANCE = 6.0
RIB_THICKNESS = 2.0
RIB_SPAN = 30.0
CHAMFER_SIZE = 0.8
GUSSET_THICKNESS = 6.0
GUSSET_HEIGHT = 15.0

plate = s3d.box("Bracket", OUTER_WIDTH, OUTER_HEIGHT, BASE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE)
mounts = [
    s3d.Frame((-OUTER_WIDTH / 2 + MOUNT_EDGE_CLEARANCE, -OUTER_HEIGHT / 2, BASE_THICKNESS / 2), normal=(0, -1, 0), up=(0, 0, 1)),
    s3d.Frame((OUTER_WIDTH / 2 - MOUNT_EDGE_CLEARANCE, -OUTER_HEIGHT / 2, BASE_THICKNESS / 2), normal=(0, -1, 0), up=(0, 0, 1)),
    s3d.Frame((-OUTER_WIDTH / 2 + MOUNT_EDGE_CLEARANCE, OUTER_HEIGHT / 2, BASE_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1)),
    s3d.Frame((OUTER_WIDTH / 2 - MOUNT_EDGE_CLEARANCE, OUTER_HEIGHT / 2, BASE_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1)),
]
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=mounts, depth=OUTER_HEIGHT)
cbore_tool = s3d.cylinder("Counterbore cutters", MOUNT_CBORE_DIAMETER, MOUNT_CBORE_DEPTH)
cbore_tool = s3d.at(cbore_tool, z=-MOUNT_CBORE_DEPTH)
s3d.cut(plate, s3d.at(cbore_tool, on=mounts))
slots = s3d.extrude("Vent cutters", s3d.rect(VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), BASE_THICKNESS + 2 * BASE_THICKNESS)
slots = s3d.at(slots, on=s3d.grid(VENT_COLUMNS, VENT_ROWS, VENT_SLOT_SPACING, VENT_SLOT_SPACING).move(x=-5, y=1), z=-BASE_THICKNESS)
s3d.cut(plate, slots)
gusset = s3d.extrude("Gusset", s3d.poly([(0, 0), (GUSSET_THICKNESS, 0), (0, -GUSSET_HEIGHT)]), BASE_THICKNESS / 2)
gusset = s3d.at(gusset, x=-OUTER_WIDTH / 2 + WALL_THICKNESS, y=-OUTER_HEIGHT / 2 + WALL_THICKNESS)
s3d.join(plate, gusset)