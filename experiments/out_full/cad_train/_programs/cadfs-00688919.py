import sand3d as s3d

LEFT_X = -28.55
BOTTOM_Y = 0.0
TOP_Y = 39.43
RIGHT_X = 11.17
EXTRUSION_OFFSET = 25.4
EXTRUSION_DEPTH = 50.8

profile = s3d.poly([(LEFT_X, BOTTOM_Y), (RIGHT_X, BOTTOM_Y), (LEFT_X, TOP_Y)])
prism = s3d.extrude("ExtrudedTriangle", profile, EXTRUSION_DEPTH)
s3d.at(prism, x=-(LEFT_X + RIGHT_X) / 2, y=-(BOTTOM_Y + TOP_Y) / 2, z=EXTRUSION_OFFSET)