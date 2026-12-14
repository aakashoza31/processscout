import sand3d as s3d

RAIL_LENGTH = 100
RAIL_THICKNESS = 10
RAIL_HEIGHT = 30
POCKET_WIDTH = 30
POCKET_HEIGHT = 20
RIB_WIDTH = 8
FILLET_RADIUS = 1
CHAMFER_DIST = 0.5
HOLE_DIAMETER = 4
HOLE_OFFSET_FROM_END = 15

offset_x = RAIL_THICKNESS / 2 + RIB_WIDTH / 2
rail = s3d.box("rail", RAIL_THICKNESS, RAIL_HEIGHT, RAIL_LENGTH)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RAIL_HEIGHT, RAIL_LENGTH), on=[s3d.Frame((-offset_x, 0, 0)), s3d.Frame((offset_x, 0, 0))])
s3d.join(rail, ribs)
pocket = s3d.box("pocket", POCKET_WIDTH, POCKET_HEIGHT, RAIL_LENGTH)
s3d.fillet(pocket, FILLET_RADIUS)
s3d.cut(rail, pocket)
s3d.chamfer(rail, CHAMFER_DIST, edges="side")