import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
HEX_OUTER_RADIUS = 45.0
HEX_INNER_RADIUS = 35.0
FRAME_HEIGHT = 8.0
HOLE_DIAMETER = 3.0
CHAMFER_DISTANCE = 0.5
FILLET_RADIUS = 1.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 2.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=FILLET_RADIUS), BASE_THICKNESS)
outer_frame = s3d.extrude("outer frame", s3d.polygon(6, HEX_OUTER_RADIUS), FRAME_HEIGHT, on=base.face("top"))
s3d.join(base, outer_frame)
inner_cut = s3d.extrude("inner cut", s3d.polygon(6, HEX_INNER_RADIUS), FRAME_HEIGHT, on=base.face("top"))
s3d.cut(base, inner_cut)
pocket = s3d.extrude("pocket tool", s3d.rect(POCKET_LENGTH, POCKET_WIDTH), POCKET_DEPTH)
pocket = s3d.at(pocket, z=BASE_THICKNESS + FRAME_HEIGHT - POCKET_DEPTH)
s3d.cut(base, pocket)
holes = [(-20.0, 15.0), (0.0, 15.0), (20.0, 15.0), (-20.0, -15.0), (0.0, -15.0), (20.0, -15.0), (0.0, 0.0)]
s3d.hole(base, HOLE_DIAMETER, on=holes)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30)