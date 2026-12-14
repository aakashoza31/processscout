import sand3d as s3d
import math

HEX_DIAMETER = 80.0
PLATE_THICKNESS = 8.0
CORNER_CHAMFER = 2.0
BOSS_DIA = 30.0
BOSS_HT = 12.0
BOSS_CHAMFER = 1.0
CLIP_WIDTH = 15.0
CLIP_THICK = 6.0
CLIP_DEPTH = 10.0
HOLE_DIA = 5.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 30.0

plate = s3d.extrude("plate", s3d.polygon(6, HEX_DIAMETER), PLATE_THICKNESS, on=s3d.Frame().turn(rz=30))
s3d.chamfer(plate, CORNER_CHAMFER, edges="bottom")
boss = s3d.cylinder("boss", BOSS_DIA, BOSS_HT)
s3d.chamfer(boss, BOSS_CHAMFER, edges="bottom")
boss = s3d.at(boss, z=PLATE_THICKNESS)
s3d.join(plate, boss)
slot_length = CLIP_DEPTH + CORNER_CHAMFER
slot_center_x = HEX_DIAMETER / 2 * math.cos(math.pi / 6)
slot = s3d.at(s3d.box("clip_slot", slot_length, CLIP_WIDTH, CLIP_THICK), x=slot_center_x - slot_length / 2, z=(PLATE_THICKNESS - CLIP_THICK) / 2)
s3d.cut(plate, slot, s3d.transform(s3d.copy(slot), mirror="x"))
s3d.hole(plate, HOLE_DIA, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))