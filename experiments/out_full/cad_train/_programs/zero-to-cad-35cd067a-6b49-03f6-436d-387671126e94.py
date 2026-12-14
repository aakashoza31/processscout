import sand3d as s3d
import math

OUTER_RADIUS = 30.0
WALL_THICKNESS = 5.0
CAGE_HEIGHT = 80.0
SLOT_WIDTH = 12.0
SLOT_SPACING_ANGLE = 45.0
NUM_SLOTS = 8
CHAMFER_SIZE = 1.0

INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
CHAMFER_RADIUS_OFFSET = CHAMFER_SIZE / math.cos(math.radians(30.0))
TOP_OUTER_RADIUS = OUTER_RADIUS - CHAMFER_RADIUS_OFFSET
TOP_INNER_RADIUS = INNER_RADIUS + CHAMFER_RADIUS_OFFSET
BEVEL_START_Z = CAGE_HEIGHT - CHAMFER_SIZE

cage = s3d.extrude("Cage", s3d.polygon(6, OUTER_RADIUS * 2), BEVEL_START_Z)
inner = s3d.extrude("Inner", s3d.polygon(6, INNER_RADIUS * 2), BEVEL_START_Z)
s3d.cut(cage, inner)
top_outer = s3d.extrude("TopOuter", s3d.polygon(6, TOP_OUTER_RADIUS * 2), CHAMFER_SIZE, on=s3d.Frame((0, 0, BEVEL_START_Z)))
top_inner = s3d.extrude("TopInner", s3d.polygon(6, TOP_INNER_RADIUS * 2), CHAMFER_SIZE, on=s3d.Frame((0, 0, BEVEL_START_Z)))
s3d.cut(top_outer, top_inner)
s3d.join(cage, top_outer)
slot_tool = s3d.box("Slot", OUTER_RADIUS * 2, SLOT_WIDTH, CAGE_HEIGHT)
slots = s3d.at(slot_tool, z=-CAGE_HEIGHT / 2, on=s3d.ring(NUM_SLOTS, 0, start=0, angle=360))
s3d.cut(cage, slots)
