import sand3d as s3d
BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_HEIGHT = 8.0
OUTER_HEX_DIAMETER = 70.0
INNER_HEX_DIAMETER = 50.0
HOLE_RADIUS = 2.0
HOLE_DEPTH = 4.0
PATTERN_RADIUS = 22.0
CHAMFER_DIST = 0.5
base = s3d.box("Part", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges="bottom")
outer = s3d.extrude("OuterFrame", s3d.polygon(6, OUTER_HEX_DIAMETER / 2.0), FRAME_HEIGHT)
s3d.at(outer, z=BASE_THICKNESS)
s3d.join(base, outer)
inner = s3d.extrude("InnerOpening", s3d.polygon(6, INNER_HEX_DIAMETER / 2.0), FRAME_HEIGHT)
s3d.at(inner, z=BASE_THICKNESS)
s3d.cut(base, inner)
s3d.chamfer(base, CHAMFER_DIST, edges="side")