import sand3d as s3d

TOP_Y = 73.4
LEFT_X = -70.74
BOTTOM_Y = -68.18
RIGHT_X = 65.7
EXTRUSION_DEPTH = 300.0
EXTRUSION_OFFSET = 25.4
CHAMFER_WIDTH = 5.08

profile = s3d.poly([(0, TOP_Y), (LEFT_X, 0), (0, BOTTOM_Y), (RIGHT_X, 0)])
part = s3d.extrude("ExtrudedChamferedProfile", profile, EXTRUSION_DEPTH)
s3d.chamfer(part, CHAMFER_WIDTH, edges="side")
s3d.at(part, x=-(LEFT_X + RIGHT_X) / 2, y=-(TOP_Y + BOTTOM_Y) / 2, z=0)