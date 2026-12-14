import sand3d as s3d

OVERALL_DIAMETER = 60.0
SHAFT_DIAMETER = 20.0
COLLAR_WIDTH = 20.0
GROOVE_WIDTH = 8.0
GROOVE_DEPTH = 2.0
HOLE_DIAMETER = 4.0
HOLE_ANGLE_SPACING = 90.0
HOLE_OFFSET_RADIAL = OVERALL_DIAMETER / 2 - 3.0
CHAMFER_SIZE = 0.5

collar = s3d.tube("Collar", OVERALL_DIAMETER, SHAFT_DIAMETER, COLLAR_WIDTH)
groove_tool = s3d.box("groove tool", GROOVE_DEPTH, OVERALL_DIAMETER * 1.5, GROOVE_WIDTH)
groove_tool = s3d.at(groove_tool, x=OVERALL_DIAMETER / 2 - GROOVE_DEPTH / 2, z=(COLLAR_WIDTH - GROOVE_WIDTH) / 2)
s3d.cut(collar, groove_tool)
screw_tool = s3d.cylinder("radial hole tool", HOLE_DIAMETER, OVERALL_DIAMETER)
screw_tool = s3d.at(screw_tool, x=OVERALL_DIAMETER / 2 - 3.0, z=COLLAR_WIDTH / 2, ry=90)
screw_frames = s3d.ring(4, 0, start=0, angle=360)
s3d.cut(collar, s3d.at(screw_tool, on=screw_frames))
s3d.chamfer(collar, CHAMFER_SIZE, angle=30)
