import sand3d as s3d

OUTER_DIAMETER = 80.0
HEIGHT = 30.0
WALL_THICKNESS = 5.0
TOP_CHAMFER = 2.0
BOSS_WIDTH = 15.0
BOSS_HEIGHT = 8.0
BOSS_DEPTH = 6.0
HOLE_DIAMETER = 8.0
HOLE_COUNT = 4
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 4.0
SLOT_DEPTH = 3.0

outer = s3d.cylinder("body", OUTER_DIAMETER, HEIGHT)
inner_cavity_height = HEIGHT - 2 * WALL_THICKNESS
cavity = s3d.at(s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, inner_cavity_height), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
hole_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS / 2
s3d.hole(outer, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, hole_radius), depth=HEIGHT)
slot_cutter_depth = SLOT_DEPTH + WALL_THICKNESS
slot_cutter_width = SLOT_WIDTH + WALL_THICKNESS
slot_cutter_height = SLOT_HEIGHT + WALL_THICKNESS
slot = s3d.at(s3d.box("slot tool", slot_cutter_depth, slot_cutter_width, slot_cutter_height), x=OUTER_DIAMETER / 2 - SLOT_DEPTH / 2 - slot_cutter_depth / 2, y=0, z=HEIGHT / 2 - slot_cutter_height / 2)
s3d.cut(outer, slot)
s3d.chamfer(outer, TOP_CHAMFER, angle=30)