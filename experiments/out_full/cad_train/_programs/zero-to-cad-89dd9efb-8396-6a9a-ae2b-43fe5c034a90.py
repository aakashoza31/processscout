import sand3d as s3d
import math

OUTER_WIDTH = 80.0
OUTER_DEPTH = 60.0
OUTER_HEIGHT = 10.0
WALL_THICKNESS = 5.0
CAVITY_DEPTH = 8.0
TAB_WIDTH = 20.0
TAB_DEPTH = 10.0
KEY_SLOT_WIDTH = 10.0
KEY_SLOT_HEIGHT = 8.0
FILLET_RADIUS = 5.0
CHAMFER_DISTANCE = 1.0

outer = s3d.extrude("XMountSocket", s3d.poly([
    (-OUTER_WIDTH / 2, -OUTER_DEPTH / 2),
    (OUTER_WIDTH / 2, -OUTER_DEPTH / 2),
    (OUTER_WIDTH / 2, OUTER_DEPTH / 2 - FILLET_RADIUS),
    s3d.arc(center=(OUTER_WIDTH / 2 - FILLET_RADIUS, OUTER_DEPTH / 2 - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (-OUTER_WIDTH / 2, OUTER_DEPTH / 2),
]), OUTER_HEIGHT)
cavity = s3d.box("cavity", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS, CAVITY_DEPTH)
s3d.cut(outer, cavity)
slot_cutter_depth = WALL_THICKNESS + CHAMFER_DISTANCE
slot = s3d.box("slot", slot_cutter_depth, KEY_SLOT_HEIGHT, OUTER_HEIGHT + CHAMFER_DISTANCE)
s3d.cut(outer, s3d.at(slot, x=OUTER_WIDTH / 2 - slot_cutter_depth / 2))
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=20.0)