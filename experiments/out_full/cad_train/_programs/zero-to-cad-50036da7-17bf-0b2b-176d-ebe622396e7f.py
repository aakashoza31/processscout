import sand3d as s3d
import math
OUTER_DIAMETER = 60.0
BASE_THICKNESS = 12.0
WALL_THICKNESS = 2.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 2.0
RIB_COUNT = 8
GEAR_CAVITY_DIAMETER = 25.0
GEAR_TOOTH_COUNT = 12
GEAR_TOOTH_DEPTH = 2.0
CHAMFER_DISTANCE = 0.6
SLOT_WIDTH = 6.0
SLOT_DEPTH = WALL_THICKNESS
TOOTH_WIDTH = (2 * 3.14 * (GEAR_CAVITY_DIAMETER / 2)) / GEAR_TOOTH_COUNT * 0.4
CUTTER_EXTRA_DEPTH = BASE_THICKNESS
base = s3d.cylinder("Base", OUTER_DIAMETER, BASE_THICKNESS)
rib_radius = OUTER_DIAMETER / 2 - RIB_WIDTH / 2
ribs = s3d.at(s3d.extrude("Peripheral rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_HEIGHT), on=s3d.ring(RIB_COUNT, rib_radius), z=BASE_THICKNESS)
s3d.join(base, ribs)
cutter_depth = BASE_THICKNESS + CUTTER_EXTRA_DEPTH
cavity = s3d.at(s3d.cylinder("Gear cavity cutter", GEAR_CAVITY_DIAMETER, cutter_depth), z=-CUTTER_EXTRA_DEPTH / 2)
tooth_radius = GEAR_CAVITY_DIAMETER / 2 + GEAR_TOOTH_DEPTH / 2
tooths = s3d.at(s3d.extrude("Cavity tooth", s3d.rect(TOOTH_WIDTH, GEAR_TOOTH_DEPTH), cutter_depth), on=s3d.ring(GEAR_TOOTH_COUNT, tooth_radius), z=-CUTTER_EXTRA_DEPTH / 2)
s3d.join(cavity, tooths)
s3d.cut(base, cavity)
slot_height = BASE_THICKNESS - 2 * WALL_THICKNESS
slot_cutter_depth = SLOT_DEPTH + CHAMFER_DISTANCE
slot = s3d.at(s3d.box("Sliding slot cutter", slot_cutter_depth, SLOT_WIDTH, slot_height), x=OUTER_DIAMETER / 2 - SLOT_DEPTH / 2, z=WALL_THICKNESS)
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30)