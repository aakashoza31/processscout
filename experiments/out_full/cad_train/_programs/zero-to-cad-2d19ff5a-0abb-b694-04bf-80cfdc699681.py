import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 80.0
BASE_THICKNESS = 8.0
RIM_OUTER_RADIUS = 30.0
RIM_THICKNESS = 4.0
RIM_HEIGHT = 12.0
HOLE_DIAMETER = 5.0
HOLE_CIRCLE_RADIUS = 18.0
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 10.0
SLOT_DEPTH = 4.0

result = s3d.box("result", BASE_WIDTH, BASE_LENGTH, BASE_THICKNESS)
outer = s3d.at(s3d.extrude("outer rim", s3d.polygon(6, RIM_OUTER_RADIUS), RIM_HEIGHT), z=BASE_THICKNESS)
result = s3d.join(result, outer)
result = s3d.hole(result, HOLE_DIAMETER, on=s3d.ring(6, HOLE_CIRCLE_RADIUS))
inner = s3d.at(s3d.extrude("inner cutter", s3d.polygon(6, RIM_OUTER_RADIUS - RIM_THICKNESS), RIM_HEIGHT), z=BASE_THICKNESS)
result = s3d.cut(result, inner)
slot = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_DEPTH, RIM_HEIGHT + BASE_THICKNESS), x=RIM_OUTER_RADIUS, z=BASE_THICKNESS / 2)
result = s3d.cut(result, slot)
s3d.chamfer(result, CHAMFER_SIZE, edges="side")