import sand3d as s3d

FRAME_WIDTH = 80.0
FRAME_HEIGHT = 60.0
FRAME_DEPTH = 15.0
WALL_THICKNESS = 4.0
CAVITY_WIDTH = 40.0
CAVITY_HEIGHT = 30.0
SPLIT_GAP = 2.0
SPLIT_SLOT_DEPTH = 7.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 10.0
BOSS_OFFSET_X = 20.0
BOSS_OFFSET_Y = 15.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 4.0

part = s3d.box("Frame", FRAME_WIDTH, FRAME_HEIGHT, FRAME_DEPTH)
s3d.pocket(part, s3d.rect(CAVITY_WIDTH, CAVITY_HEIGHT), depth=FRAME_DEPTH)
slot = s3d.extrude("Split slot", s3d.rect(SPLIT_GAP, FRAME_HEIGHT), SPLIT_SLOT_DEPTH)
s3d.cut(part, slot)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.hole(boss, HOLE_DIAMETER)
bosses = s3d.at(boss, on=s3d.grid(2, 2, FRAME_WIDTH - 2 * BOSS_OFFSET_X, FRAME_HEIGHT - 2 * BOSS_OFFSET_Y))
s3d.join(part, bosses)
s3d.chamfer(part, CHAMFER_DISTANCE, edges="top")