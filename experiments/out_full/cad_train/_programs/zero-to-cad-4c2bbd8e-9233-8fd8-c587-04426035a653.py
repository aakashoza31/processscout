import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 15.0
MOUNT_TAB_LENGTH = 20.0
MOUNT_TAB_WIDTH = 6.0
GROOVE_WIDTH = 22.0
GROOVE_DEPTH = 5.0
GROOVE_STEP_WIDTH = 12.0
GROOVE_STEP_DEPTH = 10.0
HOLE_DIAMETER = 4.5
HOLE_ROW_OFFSET = 12.0
HOLE_SPACING = 20.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 6.0
RIB_SPACING = 15.0

base = s3d.at(s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT), z=RIB_HEIGHT)
tabs = s3d.at(s3d.box("Mounting tab", MOUNT_TAB_LENGTH, MOUNT_TAB_WIDTH, BLOCK_HEIGHT), z=RIB_HEIGHT)
tabs = s3d.at(tabs, on=[s3d.Frame((0, BLOCK_WIDTH / 2 + MOUNT_TAB_WIDTH / 2, 0)), s3d.Frame((0, -BLOCK_WIDTH / 2 - MOUNT_TAB_WIDTH / 2, 0))])
s3d.join(base, tabs)
groove = s3d.at(s3d.extrude("Groove", s3d.rect(GROOVE_WIDTH, BLOCK_WIDTH), GROOVE_DEPTH), z=BLOCK_HEIGHT + RIB_HEIGHT - GROOVE_DEPTH)
s3d.cut(base, groove)
step = s3d.at(s3d.extrude("Groove step", s3d.rect(GROOVE_STEP_WIDTH, BLOCK_WIDTH), GROOVE_STEP_DEPTH - GROOVE_DEPTH), z=RIB_HEIGHT + BLOCK_HEIGHT - GROOVE_STEP_DEPTH)
s3d.cut(base, step)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(3, 2, HOLE_SPACING, 2 * HOLE_ROW_OFFSET))
ribs = s3d.at(s3d.box("Bottom rib", RIB_WIDTH, BLOCK_WIDTH / 2, RIB_HEIGHT), on=s3d.grid(6, 1, RIB_SPACING))
s3d.join(base, ribs)
s3d.fillet(base, FILLET_RADIUS, edges="top")
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")