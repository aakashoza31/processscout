import sand3d as s3d

BODY_WIDTH = 50.0
BODY_DEPTH = 50.0
BODY_HEIGHT = 15.0
BOSS_RADIUS = 12.0
BOSS_EXTRA_HEIGHT = 5.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_RADIUS = 3.0
POCKET_WIDTH = 12.0
POCKET_HEIGHT = 8.0
POCKET_DEPTH = 4.0
POCKET_OFFSET = 20.0
SLOT_LENGTH = 14.0
SLOT_WIDTH = 3.0

base = s3d.extrude("base", s3d.rect(BODY_WIDTH, BODY_DEPTH, chamfer=CHAMFER_SIZE), BODY_HEIGHT)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BODY_HEIGHT + BOSS_EXTRA_HEIGHT), z=0)
s3d.join(base, boss)
s3d.hole(base, 2 * MOUNT_HOLE_RADIUS, on=(0, 0), depth=BODY_HEIGHT + BOSS_EXTRA_HEIGHT)
side_x = BODY_WIDTH / 2 - POCKET_DEPTH / 2
pocket_tool = s3d.at(s3d.box("pocket_tool", POCKET_DEPTH * 2, POCKET_WIDTH, POCKET_HEIGHT), x=side_x, y=POCKET_OFFSET, z=BODY_HEIGHT / 2)
s3d.cut(base, pocket_tool)
slot_center_x = side_x
slot_tool = s3d.at(s3d.extrude("slot_body", s3d.rect(SLOT_LENGTH - SLOT_WIDTH, SLOT_WIDTH), POCKET_DEPTH * 2), x=slot_center_x, y=POCKET_OFFSET, z=BODY_HEIGHT / 2, ry=90)
slot_caps = s3d.at(s3d.cylinder("slot_cap", SLOT_WIDTH, POCKET_DEPTH * 2), on=s3d.grid(1, 2, 0, SLOT_LENGTH - SLOT_WIDTH).move(x=slot_center_x, y=POCKET_OFFSET, z=BODY_HEIGHT / 2), ry=90)
s3d.cut(base, slot_tool, slot_caps)