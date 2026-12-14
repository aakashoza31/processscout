import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 8.0
BASE_FILLET = 1.0
BORDER_HEIGHT = 6.0
BORDER_MARGIN = 5.0
FRAME_WIDTH = 4.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 4.0
HOLE_COUNT = 5
HOLE_SPACING = 10.0
POLYGON_SIDES = 8
OUTER_RADIUS = min(BASE_LENGTH, BASE_WIDTH) / 2.0 - BORDER_MARGIN
INNER_RADIUS = OUTER_RADIUS - FRAME_WIDTH

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=BASE_FILLET), BASE_THICKNESS)
outer = s3d.extrude("frame_outer", s3d.polygon(POLYGON_SIDES, OUTER_RADIUS), BORDER_HEIGHT)
outer = s3d.at(outer, z=BASE_THICKNESS)
inner = s3d.extrude("frame_inner", s3d.polygon(POLYGON_SIDES, INNER_RADIUS), BORDER_HEIGHT)
inner = s3d.at(inner, z=BASE_THICKNESS)
s3d.cut(outer, inner)
s3d.chamfer(outer, CHAMFER_DISTANCE, edges="side")
s3d.join(base, outer)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))