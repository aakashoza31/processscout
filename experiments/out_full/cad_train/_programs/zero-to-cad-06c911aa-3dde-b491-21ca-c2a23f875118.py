import sand3d as s3d

OVERALL_WIDTH = 80
OVERALL_LENGTH = 50
OVERALL_THICKNESS = 4
WALL_THICKNESS = 0.8
CHAMFER_DIST = 0.3
LATCH_BOSS_DIA = 8
LATCH_BOSS_HEIGHT = 6
LABEL_WIDTH = 30
LABEL_LENGTH = 10
LABEL_DEPTH = 1
SLOT_HEIGHT = 6
SLOT_LEN = OVERALL_WIDTH - 2 * WALL_THICKNESS
HOLE_DIA = 4
HOLE_OFFSET = 15

outer = s3d.extrude("Enclosure", s3d.rect(OVERALL_WIDTH, OVERALL_LENGTH, chamfer=CHAMFER_DIST), OVERALL_THICKNESS)
inner_width = OVERALL_WIDTH - 2 * WALL_THICKNESS
inner_length = OVERALL_LENGTH - 2 * WALL_THICKNESS
inner_height = OVERALL_THICKNESS - 2 * WALL_THICKNESS
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(inner_width, inner_length, chamfer=0.01), inner_height), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
boss_y = OVERALL_LENGTH / 2 - LATCH_BOSS_DIA
boss = s3d.at(s3d.cylinder("Latch boss", LATCH_BOSS_DIA, LATCH_BOSS_HEIGHT), x=0, y=boss_y)
s3d.join(outer, boss)
s3d.pocket(outer, s3d.rect(LABEL_WIDTH, LABEL_LENGTH), depth=LABEL_DEPTH, on=outer.face("top"))
slot = s3d.at(s3d.box("Side slot", WALL_THICKNESS * 2, SLOT_HEIGHT, SLOT_LEN), x=OVERALL_WIDTH / 2 - WALL_THICKNESS / 2, y=0, z=OVERALL_THICKNESS / 2 - SLOT_LEN / 2)
s3d.cut(outer, slot)
hole_frames = s3d.grid(2, 2, OVERALL_WIDTH - 2 * HOLE_OFFSET, OVERALL_LENGTH - 2 * HOLE_OFFSET)
s3d.hole(outer, HOLE_DIA, on=hole_frames)
