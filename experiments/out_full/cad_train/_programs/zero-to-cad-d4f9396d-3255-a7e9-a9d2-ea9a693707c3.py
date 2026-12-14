import sand3d as s3d

RAIL_LENGTH = 100
RAIL_WIDTH = 30
RAIL_HEIGHT = 10
WALL_THICKNESS = 2
V_GROOVE_WIDTH = 12
V_GROOVE_DEPTH = 4
HOLE_DIAMETER = 5
HOLE_SPACING = 20
EDGE_MARGIN = 10
CHAMFER_SIZE = 0.5
RIB_WIDTH = 5
RIB_HEIGHT = 2
RIB_SPACING = 20

BASE_LIFT = (RIB_HEIGHT + WALL_THICKNESS / 2) / 2
rail = s3d.at(s3d.box("rail", RAIL_WIDTH, RAIL_LENGTH, RAIL_HEIGHT), z=BASE_LIFT)
s3d.chamfer(rail, CHAMFER_SIZE, edges="all", angle=30)
groove_profile = s3d.poly([(-V_GROOVE_WIDTH / 2, V_GROOVE_DEPTH - WALL_THICKNESS), (0, -V_GROOVE_DEPTH), (V_GROOVE_WIDTH / 2, V_GROOVE_DEPTH - WALL_THICKNESS)])
groove = s3d.extrude("groove", groove_profile, RAIL_LENGTH + 2 * WALL_THICKNESS)
groove = s3d.at(groove, y=RAIL_LENGTH / 2 + WALL_THICKNESS, z=BASE_LIFT + RAIL_HEIGHT, rx=90)
s3d.cut(rail, groove)
num_holes = int((RAIL_LENGTH - 2 * EDGE_MARGIN) / HOLE_SPACING) + 1
x_spacing = 2 * (RAIL_WIDTH / 2 - WALL_THICKNESS - HOLE_DIAMETER / 2)
s3d.hole(rail, HOLE_DIAMETER, on=s3d.grid(2, num_holes, x_spacing, HOLE_SPACING))
num_ribs = int((RAIL_LENGTH - 2 * EDGE_MARGIN) / RIB_SPACING) + 1
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT + WALL_THICKNESS / 2)
ribs = s3d.at(rib, on=s3d.grid(1, num_ribs, 0, RIB_SPACING))
s3d.join(rail, ribs)