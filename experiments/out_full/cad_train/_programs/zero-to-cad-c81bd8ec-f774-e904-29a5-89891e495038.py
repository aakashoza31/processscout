import sand3d as s3d

WEB_WIDTH = 20.0
WEB_HEIGHT = 50.0
FLANGE_WIDTH = 60.0
FLANGE_THICKNESS = 10.0
THICKNESS = 8.0
ARM_WIDTH = 20.0
ARM_LENGTH = 70.0
GUSSET_HEIGHT = 30.0
GUSSET_THICKNESS = 12.0
CHAMFER_SIZE = 2.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 30.0
HOLE_OFFSET_Y = 15.0

web = s3d.extrude("Web", s3d.rect(WEB_WIDTH, WEB_HEIGHT).translate if False else s3d.poly([(-10, -65), (10, -65), (10, -15), (-10, -15)]), THICKNESS)
flange = s3d.extrude("Flange", s3d.poly([(-30, -15), (30, -15), (30, -5), (-30, -5)]), THICKNESS)
arm = s3d.extrude("Arm", s3d.poly([(-10, -5), (10, -5), (10, 63), (8, 65), (-8, 65), (-10, 63)]), THICKNESS)
gusset = s3d.extrude("Gusset", s3d.poly([(0, -15), (GUSSET_THICKNESS, -15), (0, 15)]), THICKNESS)
s3d.join(web, flange, arm, gusset)