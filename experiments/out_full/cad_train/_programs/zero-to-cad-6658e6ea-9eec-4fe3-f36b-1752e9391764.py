import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
FRAME_HEIGHT = 12.0
OUTER_HEX_RADIUS = 35.0
FRAME_THICKNESS = 4.0
HOLE_DIAMETER = 6.0
CHAMFER_DIST = 0.5
FILLET_BASE = 1.5
FILLET_FRAME = 0.8
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 4.0

base = s3d.extrude("BasePlate", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS)
s3d.fillet(base, FILLET_BASE, edges="all")
outer_frame = s3d.extrude("OuterFrame", s3d.polygon(6, OUTER_HEX_RADIUS), FRAME_HEIGHT, on=base.face("top"))
inner_radius = OUTER_HEX_RADIUS - FRAME_THICKNESS
inner_cutter = s3d.extrude("InnerOpening", s3d.polygon(6, inner_radius), FRAME_HEIGHT, on=base.face("top"))
s3d.cut(outer_frame, inner_cutter)
s3d.join(base, outer_frame)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(6, OUTER_HEX_RADIUS * 0.866))