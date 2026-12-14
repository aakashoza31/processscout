import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 25.0
BOSS_LENGTH = 20.0
BOSS_WIDTH = 15.0
BOSS_HEIGHT = 5.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 12.0
POCKET_CORNER_RADIUS = 4.0
SHELL_THICKNESS = 2.5
INNER_FILLET_RADIUS = 1.0

base = s3d.box("base", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
boss = s3d.at(s3d.box("boss", BOSS_LENGTH, BOSS_WIDTH, BOSS_HEIGHT), z=BLOCK_HEIGHT)
s3d.join(base, boss)
inner_block_length = BLOCK_LENGTH - 2 * SHELL_THICKNESS
inner_block_width = BLOCK_WIDTH - 2 * SHELL_THICKNESS
inner_block_height = BLOCK_HEIGHT - 2 * SHELL_THICKNESS
cavity = s3d.at(s3d.box("inner cavity", inner_block_length, inner_block_width, inner_block_height), z=SHELL_THICKNESS)
s3d.cut(base, cavity)
inner_boss_length = BOSS_LENGTH - 2 * SHELL_THICKNESS
inner_boss_width = BOSS_WIDTH - 2 * SHELL_THICKNESS
inner_boss_height = BOSS_HEIGHT - SHELL_THICKNESS
boss_cavity = s3d.at(s3d.box("inner boss cavity", inner_boss_length, inner_boss_width, inner_boss_height), z=BLOCK_HEIGHT-SHELL_THICKNESS)
s3d.cut(base, boss_cavity)
s3d.hole(base, MOUNT_HOLE_DIAMETER, depth=BLOCK_HEIGHT+BOSS_HEIGHT+2*SHELL_THICKNESS, on=[(MOUNT_HOLE_OFFSET,MOUNT_HOLE_OFFSET),(-MOUNT_HOLE_OFFSET,MOUNT_HOLE_OFFSET),(MOUNT_HOLE_OFFSET,-MOUNT_HOLE_OFFSET),(-MOUNT_HOLE_OFFSET,-MOUNT_HOLE_OFFSET)])
pocket_profile = s3d.rect(POCKET_LENGTH, POCKET_WIDTH, r=POCKET_CORNER_RADIUS)
pocket_cutter = s3d.at(s3d.extrude("pocket cutter", pocket_profile, POCKET_DEPTH+SHELL_THICKNESS), z=BLOCK_HEIGHT+BOSS_HEIGHT-POCKET_DEPTH)
s3d.cut(base, pocket_cutter)
s3d.fillet(base, INNER_FILLET_RADIUS, edges="side")