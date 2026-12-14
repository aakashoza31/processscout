import sand3d as s3d

OUTER_WIDTH = 80
OUTER_HEIGHT = 40
WALL_THICKNESS = 6
LENGTH = 100
WEB_GAP = 4
SPLIT_GAP_HEIGHT = 20
CHAMFER_SIZE = 1.5
CLEARANCE_HOLE_DIA = 6
HOLE_OFFSET_FROM_FRONT = 20
HOLE_OFFSET_FROM_EDGE = 10
RIB_LENGTH = LENGTH * 0.3

section = s3d.rect(OUTER_WIDTH, OUTER_HEIGHT)
channel = s3d.extrude("Channel", section, LENGTH)
cavity = s3d.at(s3d.box("Cavity", OUTER_WIDTH - WALL_THICKNESS, OUTER_HEIGHT - WALL_THICKNESS, LENGTH + 2), x=WALL_THICKNESS / 2, z=-1)
s3d.cut(channel, cavity)
slot = s3d.at(s3d.box("Split slot", WEB_GAP, SPLIT_GAP_HEIGHT, LENGTH + 2), x=-OUTER_WIDTH / 2 + WALL_THICKNESS / 2, z=-1)
s3d.cut(channel, slot)
rib = s3d.at(s3d.box("Rib", WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS, RIB_LENGTH), x=-OUTER_WIDTH / 2 + WALL_THICKNESS, z=0)
s3d.join(channel, rib)
hole_x = -OUTER_WIDTH / 2 + WALL_THICKNESS + HOLE_OFFSET_FROM_EDGE
hole_z = HOLE_OFFSET_FROM_FRONT
hole_frame = s3d.Frame((hole_x, 0, hole_z), normal=(0, 1, 0))
s3d.hole(channel, CLEARANCE_HOLE_DIA, on=hole_frame)
s3d.chamfer(channel, CHAMFER_SIZE, edges="side")