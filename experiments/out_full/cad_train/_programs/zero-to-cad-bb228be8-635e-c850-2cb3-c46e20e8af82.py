import sand3d as s3d
CHUTE_LENGTH = 80.0
CHUTE_WIDTH = 30.0
CHUTE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 8.0
FILLET_RADIUS = 0.5
CHAMFER_DISTANCE = 0.2
outer = s3d.box("Chute", CHUTE_LENGTH, CHUTE_WIDTH, CHUTE_HEIGHT)
inner_width = CHUTE_WIDTH - 2 * WALL_THICKNESS
inner_height = CHUTE_HEIGHT - WALL_THICKNESS
cutter_depth = CHUTE_LENGTH + 2 * WALL_THICKNESS
inner = s3d.at(s3d.box("Inner cut", cutter_depth, inner_width, inner_height), z=WALL_THICKNESS)
s3d.cut(outer, inner)
rib = s3d.at(s3d.box("Rib", CHUTE_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=WALL_THICKNESS)
s3d.join(outer, rib)
s3d.fillet(outer, FILLET_RADIUS, edges="side")
s3d.chamfer(outer, CHAMFER_DISTANCE, edges="top bottom")