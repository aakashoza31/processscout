import sand3d as s3d
import math

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
SLOT_WIDTH = 40.0
SLOT_HEIGHT = 10.0
SLOT_CHAMFER = 2.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 3.0
HOLE_COUNT = 3
HOLE_MARGIN = 10.0
RIB_PROTRUDE = 2.0
RIB_THICKNESS = 2.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 4.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 2.0
OUTER_FILLET = 0.5

hole_spacing = (PLATE_WIDTH - 2 * HOLE_MARGIN) / (HOLE_COUNT - 1)
hole_frames = s3d.grid(HOLE_COUNT, 1, hole_spacing)
plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
slot_tool = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT, chamfer=SLOT_CHAMFER), PLATE_THICKNESS)
s3d.cut(plate, slot_tool)
s3d.hole(plate, HOLE_DIAMETER, on=hole_frames, depth=HOLE_DEPTH)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, PLATE_HEIGHT / 2, RIB_PROTRUDE), on=hole_frames)
s3d.join(plate, boss, ribs)
pocket_tool = s3d.box("Pocket cutter", POCKET_WIDTH, POCKET_HEIGHT, POCKET_DEPTH)
s3d.cut(plate, pocket_tool)