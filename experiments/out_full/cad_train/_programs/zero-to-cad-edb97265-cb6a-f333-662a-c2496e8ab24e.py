import sand3d as s3d
OUTER_DIAMETER = 80.0
COVER_HEIGHT = 20.0
WALL_THICKNESS = 3.0
GROOVE_DEPTH = 1.5
GROOVE_WIDTH = 2.0
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 25.0
BOSS_DIAMETER = 10.0
BOSS_HEIGHT = 5.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 30.0

body = s3d.cylinder("cover", OUTER_DIAMETER, COVER_HEIGHT)
cavity = s3d.at(s3d.cylinder("interior cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, COVER_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
groove = s3d.at(s3d.cylinder("groove cutter", OUTER_DIAMETER - 2 * GROOVE_DEPTH, GROOVE_WIDTH), z=COVER_HEIGHT - GROOVE_WIDTH)
s3d.cut(body, groove)
s3d.chamfer(body, CHAMFER_SIZE, edges="top", angle=30)
boss = s3d.at(s3d.cylinder("alignment boss", BOSS_DIAMETER, BOSS_HEIGHT), z=-BOSS_HEIGHT)
s3d.join(body, boss)
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), WALL_THICKNESS * 2), z=COVER_HEIGHT - WALL_THICKNESS * 2)
s3d.cut(body, slot)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_OFFSET))