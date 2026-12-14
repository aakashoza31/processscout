import sand3d as s3d

KNOB_LENGTH = 60.0
KNOB_HEIGHT = 15.0
KNOB_DEPTH = 20.0
WALL_THICKNESS = 2.0
BOSS_WIDTH = 30.0
BOSS_HEIGHT = 10.0
BOSS_DEPTH = 8.0
CHAMFER_SIZE = 1.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 50.0
HOLE_DIAMETER = 5.0

knob = s3d.box("Knob", KNOB_LENGTH, KNOB_HEIGHT, KNOB_DEPTH)
boss = s3d.extrude("Boss", s3d.rect(BOSS_WIDTH, BOSS_HEIGHT), BOSS_DEPTH)
boss = s3d.chamfer(boss, CHAMFER_SIZE, edges="top")
boss = s3d.at(boss, z=KNOB_DEPTH)
s3d.join(knob, boss)
slot_frame = s3d.Frame((0, KNOB_HEIGHT / 2, KNOB_DEPTH / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.pocket(knob, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=WALL_THICKNESS * 1.5, on=slot_frame)
s3d.hole(knob, HOLE_DIAMETER)
