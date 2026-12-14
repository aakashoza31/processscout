import sand3d as s3d

BASE_LENGTH = 70.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 6.0
CHAMFER_DIST = 0.5
FRAME_OUTER_RADIUS = 25.0
FRAME_THICKNESS = 5.0
FRAME_HEIGHT = 10.0
HOLE_DIAMETER = 6.5
HOLE_CIRCLE_RADIUS = 20.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 2.0
BOTTOM_RIB_WIDTH = 5.0
BOTTOM_RIB_DEPTH = 2.0
BOOLEAN_EXTRA = BASE_THICKNESS + FRAME_HEIGHT

base = s3d.box("Part", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges="side", angle=30)
outer = s3d.polygon(3, FRAME_OUTER_RADIUS)
outer = s3d.at(s3d.extrude("Frame outer", outer, FRAME_HEIGHT), z=BASE_THICKNESS, rz=90)
outer_apothem = FRAME_OUTER_RADIUS / 2 * 0.5
inner_apothem = outer_apothem - FRAME_THICKNESS
inner_diameter = 2 * inner_apothem / 0.5
inner = s3d.at(s3d.extrude("Frame opening", s3d.polygon(3, inner_diameter), FRAME_HEIGHT), z=BASE_THICKNESS, rz=90)
s3d.cut(outer, inner)
s3d.join(base, outer)
s3d.fillet(base, 0.3, edges="side")
s3d.pocket(base, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=base.face("bottom"))
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(3, HOLE_CIRCLE_RADIUS), depth=BOOLEAN_EXTRA)