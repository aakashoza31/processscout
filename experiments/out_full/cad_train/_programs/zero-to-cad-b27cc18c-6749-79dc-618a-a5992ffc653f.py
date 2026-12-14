import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
CORNER_FILLET_RADIUS = 3.0
FRAME_HEIGHT = 8.0
FRAME_OUTER_DIAMETER = 50.0
FRAME_INNER_DIAMETER = 40.0
SCREW_HOLE_DIAMETER = 5.2
SCREW_HOLE_DEPTH = 6.0
CHAMFER_DISTANCE = 0.5

base = s3d.extrude("ParametricFramePlate", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=CORNER_FILLET_RADIUS), BASE_THICKNESS)
outer = s3d.extrude("outer frame", s3d.polygon(6, FRAME_OUTER_DIAMETER - 2 * CHAMFER_DISTANCE), FRAME_HEIGHT)
outer = s3d.at(outer, z=BASE_THICKNESS, rz=30)
s3d.join(base, outer)
inner = s3d.extrude("inner opening", s3d.polygon(6, FRAME_INNER_DIAMETER - 2 * CHAMFER_DISTANCE), FRAME_HEIGHT + BASE_THICKNESS + FRAME_HEIGHT)
inner = s3d.at(inner, z=BASE_THICKNESS, rz=30)
s3d.cut(base, inner)