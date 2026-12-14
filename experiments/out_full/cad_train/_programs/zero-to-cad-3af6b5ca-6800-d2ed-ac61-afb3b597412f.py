import sand3d as s3d

BASE_DIAMETER = 80.0
TOP_DIAMETER = 30.0
HEIGHT = 50.0
WALL_THICKNESS = 2.0
OUTER_CHAMFER = 1.0
BORE_DIAMETER = 10.0
FLANGE_THICKNESS = 5.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 5.0

TOTAL_HEIGHT = FLANGE_THICKNESS + HEIGHT
spacer = s3d.cylinder("flange", BASE_DIAMETER, FLANGE_THICKNESS)
outer = s3d.at(s3d.cone("outer_cone", BASE_DIAMETER, HEIGHT, d2=TOP_DIAMETER), z=FLANGE_THICKNESS)
spacer = s3d.join(spacer, outer)
s3d.chamfer(spacer, OUTER_CHAMFER, angle=20)
inner = s3d.at(s3d.cone("inner_cavity", BASE_DIAMETER - 2 * WALL_THICKNESS, TOTAL_HEIGHT - 2 * WALL_THICKNESS, d2=TOP_DIAMETER - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
spacer = s3d.cut(spacer, inner)
bore = s3d.at(s3d.cylinder("bore_tool", BORE_DIAMETER, 2 * WALL_THICKNESS), z=TOTAL_HEIGHT - 2 * WALL_THICKNESS)
spacer = s3d.cut(spacer, bore)
slot = s3d.box("slot_tool", SLOT_LENGTH, SLOT_WIDTH, FLANGE_THICKNESS + WALL_THICKNESS)
spacer = s3d.cut(spacer, slot)