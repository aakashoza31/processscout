import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 5.0
STIFFENER_THICKNESS = 2.0
STIFFENER_HEIGHT = 8.0
EDGE_CLEARANCE = 5.0
HOLE_DIAMETER = 5.0
HOLE_CHAMFER = 0.8
MOUNT_HOLE_DIAMETER = 10.0
MOUNT_HOLE_OFFSET = 10.0
ROW_SPACING = 20.0
COL_SPACING = 15.0
NUM_ROWS = 2
NUM_COLS = 4
SLOT_WIDTH = 30.0
SLOT_HEIGHT = 5.0

base = s3d.box("Result", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), PANEL_THICKNESS + 2 * HOLE_CHAMFER + 2.0), z=-HOLE_CHAMFER-1.0)
s3d.cut(base, slot)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(NUM_COLS, NUM_ROWS, COL_SPACING, ROW_SPACING))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PANEL_WIDTH - 2 * MOUNT_HOLE_OFFSET, PANEL_HEIGHT - 2 * MOUNT_HOLE_OFFSET))
s3d.chamfer(base, HOLE_CHAMFER)

stiffener_width = PANEL_WIDTH - 2 * EDGE_CLEARANCE
stiffener_z = PANEL_THICKNESS
top_stiffener_y = PANEL_HEIGHT / 2 - STIFFENER_HEIGHT / 2 - EDGE_CLEARANCE / 2
bottom_stiffener_y = -PANEL_HEIGHT / 2 + STIFFENER_HEIGHT / 2 + EDGE_CLEARANCE / 2
stiffener = s3d.at(s3d.box("stiffener", stiffener_width, STIFFENER_HEIGHT, STIFFENER_THICKNESS), y=top_stiffener_y, z=stiffener_z)
stiffener2 = s3d.at(s3d.copy(s3d.box("stiffener", stiffener_width, STIFFENER_HEIGHT, STIFFENER_THICKNESS)), y=bottom_stiffener_y, z=stiffener_z)
s3d.join(base, stiffener, stiffener2)