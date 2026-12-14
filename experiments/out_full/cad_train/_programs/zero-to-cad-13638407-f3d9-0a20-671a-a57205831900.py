import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
FRAME_HEIGHT = 8.0
OUTER_HEX_RADIUS = 35.0
INNER_HEX_RADIUS = 30.0
CENTRAL_HEX_RADIUS = 10.0
SCREW_DIAMETER = 0.5
SCREW_CIRCLE_RADIUS = 30.0
CHAMFER_SIZE = 0.5

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
outer = s3d.extrude("Frame", s3d.polygon(6, OUTER_HEX_RADIUS * 2), FRAME_HEIGHT, on=base.face("top"))
inner_tool = s3d.extrude("Inner opening", s3d.polygon(6, INNER_HEX_RADIUS * 2), FRAME_HEIGHT + BASE_THICKNESS + 2)
s3d.cut(outer, inner_tool)
s3d.chamfer(outer, CHAMFER_SIZE, angle=30)
s3d.join(base, outer)
central_tool = s3d.extrude("Central opening", s3d.polygon(6, CENTRAL_HEX_RADIUS * 2), BASE_THICKNESS + FRAME_HEIGHT + 2)
central_tool = s3d.at(central_tool, z=-1)
s3d.cut(base, central_tool)
s3d.hole(base, SCREW_DIAMETER, on=s3d.ring(6, SCREW_CIRCLE_RADIUS))