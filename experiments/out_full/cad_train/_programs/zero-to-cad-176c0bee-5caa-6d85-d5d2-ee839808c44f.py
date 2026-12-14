import sand3d as s3d

OUTER_DIAMETER = 80.0
THICKNESS = 8.0
RIB_COUNT = 12
GAP_WIDTH = 2.0
RIB_DEPTH = 3.0
CHAMFER_DISTANCE = 2.0
LOCK_HOLE_DIAMETER = 20.0
LOCK_CBORE_DIAMETER = 30.0
LOCK_CBORE_DEPTH = 5.0

part = s3d.cylinder("Part", OUTER_DIAMETER, THICKNESS)
s3d.chamfer(part, CHAMFER_DISTANCE, angle=30)
s3d.hole(part, LOCK_HOLE_DIAMETER, cbore=(LOCK_CBORE_DIAMETER, LOCK_CBORE_DEPTH))
radial_tool = s3d.extrude("Radial cut", s3d.rect(GAP_WIDTH, RIB_DEPTH), THICKNESS + 0.016)
radial_tool = s3d.at(radial_tool, z=-0.008)
radial_tools = s3d.at(radial_tool, on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2 - RIB_DEPTH / 2))
s3d.cut(part, radial_tools)