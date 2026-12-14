import sand3d as s3d

HALF_BOTTOM_WIDTH = 342.9
HALF_TOP_WIDTH = 457.2
BOTTOM_Y = -63.5
TOP_Y = 190.5
EXTRUSION_DEPTH = 101.6

profile = s3d.poly([(-HALF_BOTTOM_WIDTH, BOTTOM_Y), (HALF_BOTTOM_WIDTH, BOTTOM_Y), (HALF_TOP_WIDTH, TOP_Y), (-HALF_TOP_WIDTH, TOP_Y)])
body = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(body, y=-(BOTTOM_Y + TOP_Y) / 2)