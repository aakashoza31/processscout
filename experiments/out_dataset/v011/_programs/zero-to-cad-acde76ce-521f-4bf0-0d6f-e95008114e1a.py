import sand3d as s3d

TAB_WIDTH = 70.0
TAB_HEIGHT = 30.0
THICKNESS = 10.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 5.0
HOLE_DIAMETER = 5.0
OUTER_FILLET = 0.5
EDGE_CHAMFER = 0.5

part = s3d.extrude("Part", s3d.poly([(-TAB_WIDTH / 2, -TAB_HEIGHT / 2), (TAB_WIDTH / 2, -TAB_HEIGHT / 2), (TAB_WIDTH / 2, TAB_HEIGHT / 2 - RIB_HEIGHT), (TAB_WIDTH / 2 - RIB_WIDTH, TAB_HEIGHT / 2 - RIB_HEIGHT), (TAB_WIDTH / 2 - RIB_WIDTH, TAB_HEIGHT / 2), (-TAB_WIDTH / 2, TAB_HEIGHT / 2)]), THICKNESS)
s3d.chamfer(part, EDGE_CHAMFER, edges="side")
s3d.fillet(part, OUTER_FILLET, edges="top")
s3d.hole(part, HOLE_DIAMETER, on=(0, 0))