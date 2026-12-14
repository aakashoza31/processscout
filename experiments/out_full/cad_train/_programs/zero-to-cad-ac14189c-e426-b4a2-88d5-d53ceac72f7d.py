import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 80.0
BASE_THICKNESS = 5.0
BORDER_HEIGHT = 8.0
OUTER_RADIUS = 35.0
INNER_RADIUS = 30.0
SCREW_HOLE_DIAMETER = 4.0
HOLE_CIRCLE_RADIUS = 20.0
CHAMFER_DISTANCE = 0.5
POCKET_WIDTH = 30.0
POCKET_DEPTH = 12.0
POCKET_HEIGHT = 20.0

part = s3d.box("Part", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
outer = s3d.at(s3d.extrude("Outer border", s3d.polygon(6, OUTER_RADIUS), BORDER_HEIGHT), z=BASE_THICKNESS)
inner = s3d.at(s3d.extrude("Inner cutter", s3d.polygon(6, INNER_RADIUS), BORDER_HEIGHT), z=BASE_THICKNESS)
s3d.join(part, outer)
s3d.cut(part, inner)
s3d.hole(part, SCREW_HOLE_DIAMETER, on=s3d.ring(6, HOLE_CIRCLE_RADIUS))
side_frame = s3d.Frame(origin=(-BASE_WIDTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
pocket = s3d.at(s3d.box("Pocket cutter", POCKET_DEPTH + BASE_THICKNESS + BORDER_HEIGHT, POCKET_WIDTH, POCKET_HEIGHT), on=side_frame, x=POCKET_DEPTH / 2)
s3d.cut(part, pocket)
s3d.chamfer(part, CHAMFER_DISTANCE, edges="side", angle=30)
