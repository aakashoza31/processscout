import sand3d as s3d
CHUTE_LENGTH = 80.0
CHUTE_WIDTH = 30.0
CHUTE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
INTERIOR_RADIUS = 8.0
TOP_BEVEL = 4.0
RIB_THICKNESS = 2.0
RIB_SPACING = 15.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
CHAMFER_DIST = 1.0

part = s3d.box("Chute", CHUTE_WIDTH, CHUTE_LENGTH, CHUTE_HEIGHT)
s3d.chamfer(part, TOP_BEVEL, edges="top")
cavity_width = CHUTE_WIDTH - 2 * WALL_THICKNESS
cavity_length = CHUTE_HEIGHT - WALL_THICKNESS
cutter_depth = CHUTE_LENGTH + CHUTE_HEIGHT
cavity = s3d.at(s3d.box("Cavity", cavity_width, cavity_length, cutter_depth), y=0, z=CHUTE_HEIGHT - cutter_depth / 2)
s3d.cut(part, cavity)
s3d.fillet(part, INTERIOR_RADIUS, edges="bottom")
rib_count = int(CHUTE_LENGTH // RIB_SPACING)
rib = s3d.at(s3d.box("Rib pocket", RIB_THICKNESS, RIB_THICKNESS, CHUTE_HEIGHT - 2 * WALL_THICKNESS), x=0, y=CHUTE_LENGTH / 2 - RIB_THICKNESS / 2, z=WALL_THICKNESS)
s3d.cut(part, rib)
hole_count = int((CHUTE_LENGTH - 2 * WALL_THICKNESS) // HOLE_SPACING) + 1
hole_frames = [s3d.Frame((0, (i - (hole_count - 1) / 2) * HOLE_SPACING, CHUTE_HEIGHT / 2), normal=(1, 0, 0)) for i in range(hole_count)]
s3d.hole(part, HOLE_DIAMETER, on=hole_frames)