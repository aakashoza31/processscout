import sand3d as s3d

RAIL_LENGTH = 80.0
OUTER_WIDTH = 20.0
OUTER_DEPTH = 12.0
WALL_THICKNESS = 2.0
RIB_WIDTH = 3.0
RIB_DEPTH = 3.0
RIB_HEIGHT = 30.0
RIB_SPACING = 20.0
CHAMFER_DISTANCE = 1.5

rail = s3d.box("rail", OUTER_WIDTH, OUTER_DEPTH, RAIL_LENGTH)
s3d.chamfer(rail, CHAMFER_DISTANCE, edges="top bottom")
cavity = s3d.box("inner cavity", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS, RAIL_LENGTH)
s3d.cut(rail, cavity)

def rib(z):
    return s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), x=OUTER_WIDTH / 2 - RIB_WIDTH / 2, y=OUTER_DEPTH / 2 - RIB_DEPTH / 2, z=z)

s3d.join(rail, rib(-40.0), rib(-20.0), rib(0.0))