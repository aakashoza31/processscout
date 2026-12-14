import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
WALL_THICKNESS = 5.0
SLOT_WIDTH = 10.0
SLOT_LEG_X = 40.0
SLOT_LEG_Y = 30.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET_X = 20.0
MOUNT_HOLE_OFFSET_Y = 15.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 5.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 15.0
POCKET_HEIGHT = 5.0

part = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
slot_x = -BLOCK_LENGTH / 2 + WALL_THICKNESS + SLOT_WIDTH / 2
slot_h_y = -BLOCK_WIDTH / 2 + WALL_THICKNESS + SLOT_WIDTH / 2 + SLOT_LEG_Y
slot_v_y = -BLOCK_WIDTH / 2 + WALL_THICKNESS + SLOT_WIDTH / 2
slot_h = s3d.box("Horizontal slot tool", SLOT_WIDTH, SLOT_LEG_X, BLOCK_HEIGHT / 2 + 1.0)
s3d.at(slot_h, x=slot_x, y=slot_h_y, z=BLOCK_HEIGHT / 2)
slot_v = s3d.box("Vertical slot tool", SLOT_WIDTH, SLOT_LEG_Y, BLOCK_HEIGHT / 2 + 1.0)
s3d.at(slot_v, x=slot_x, y=slot_v_y, z=BLOCK_HEIGHT / 2)
s3d.join(slot_h, slot_v)
s3d.cut(part, slot_h)
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET_X, 2 * MOUNT_HOLE_OFFSET_Y))
rib = s3d.box("Bottom rib", RIB_WIDTH, BLOCK_LENGTH - 2 * WALL_THICKNESS, RIB_HEIGHT)
s3d.at(rib, z=-RIB_HEIGHT)
s3d.join(part, rib)
pocket_x = -BLOCK_LENGTH / 2 + WALL_THICKNESS + POCKET_WIDTH / 2
pocket_tool = s3d.box("Cable pocket tool", POCKET_WIDTH, POCKET_DEPTH, POCKET_HEIGHT + 2.0)
s3d.at(pocket_tool, x=pocket_x, z=BLOCK_HEIGHT - POCKET_HEIGHT)
s3d.cut(part, pocket_tool)
s3d.fillet(part, FILLET_RADIUS, edges="side")
s3d.chamfer(part, CHAMFER_DISTANCE, edges="top")