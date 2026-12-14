import sand3d as s3d

HALF_WIDTH = 152.4
BOTTOM_Y = -200.025
RIGHT_TOP_Y = -104.775
LEFT_TOP_Y = 200.025
EXTRUSION_DEPTH = 12.7

profile = s3d.poly([(-HALF_WIDTH, BOTTOM_Y), (HALF_WIDTH, BOTTOM_Y), (HALF_WIDTH, RIGHT_TOP_Y), (-HALF_WIDTH, LEFT_TOP_Y)])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, y=-(BOTTOM_Y + LEFT_TOP_Y) / 2)