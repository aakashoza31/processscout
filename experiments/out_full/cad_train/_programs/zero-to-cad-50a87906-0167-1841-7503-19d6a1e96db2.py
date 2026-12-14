import sand3d as s3d

COVER_WIDTH = 80.0
COVER_HEIGHT = 60.0
COVER_THICKNESS = 8.0
RIDGE_HEIGHT = 2.0
RIDGE_THICKNESS = 1.5
CHAMFER_DIST = 1.0
MOUNT_HOLE_DIA = 3.0
MOUNT_HOLE_OFFSET = 10.0
VENT_SLOT_WIDTH = 4.0
VENT_SLOT_LENGTH = 15.0
CENTRAL_BOSS_DIA = 12.0
CENTRAL_BOSS_HEIGHT = 3.0

plate = s3d.extrude("cover", s3d.rect(COVER_WIDTH, COVER_HEIGHT), COVER_THICKNESS)
ridge = s3d.extrude("ridge", s3d.rect(COVER_WIDTH + 2 * RIDGE_THICKNESS, COVER_HEIGHT + 2 * RIDGE_THICKNESS), RIDGE_HEIGHT)
ridge = s3d.at(ridge, z=COVER_THICKNESS)
inner = s3d.extrude("ridge inner", s3d.rect(COVER_WIDTH, COVER_HEIGHT), RIDGE_HEIGHT)
inner = s3d.at(inner, z=COVER_THICKNESS)
s3d.cut(ridge, inner)
s3d.join(plate, ridge)

vent_x = COVER_WIDTH / 2 + 0.01
vent_y = COVER_HEIGHT / 2 + 0.01
vent_tool = s3d.box("vent cutter", VENT_SLOT_WIDTH, VENT_SLOT_LENGTH, COVER_THICKNESS / 2)
vent_tool = s3d.at(vent_tool, x=vent_x, z=0)
vent_frames = [s3d.Frame((0, 0, 0)), s3d.Frame((-2 * vent_x, 0, 0)), s3d.Frame((-vent_x, vent_y, 0)), s3d.Frame((-vent_x, -vent_y, 0))]
vent_tools = s3d.at(vent_tool, on=vent_frames)
s3d.cut(plate, vent_tools)

hole_x = COVER_WIDTH / 2 - MOUNT_HOLE_OFFSET
hole_y = COVER_HEIGHT / 2 - MOUNT_HOLE_OFFSET
s3d.hole(plate, MOUNT_HOLE_DIA, depth=COVER_THICKNESS + RIDGE_HEIGHT + CENTRAL_BOSS_HEIGHT + 1, on=s3d.grid(2, 2, 2 * hole_x, 2 * hole_y))

boss = s3d.cylinder("central boss", CENTRAL_BOSS_DIA, CENTRAL_BOSS_HEIGHT)
boss = s3d.at(boss, z=COVER_THICKNESS - CENTRAL_BOSS_HEIGHT)
s3d.join(plate, boss)
s3d.chamfer(plate, CHAMFER_DIST, edges="bottom")