import sand3d as s3d

HEX_RADIUS = 15.0
EXTRUDE_LENGTH = 80.0
CENTRAL_HOLE_DIAMETER = 6.0
CHAMFER_DISTANCE = 1.0
SLOT_WIDTH = 20.0
SLOT_HEIGHT = 8.0
ARC_RADIUS = 2.0
SLOT_DEPTH = 5.0

body = s3d.extrude("Hexagonal part", s3d.polygon(6, 2 * HEX_RADIUS), EXTRUDE_LENGTH)
s3d.hole(body, CENTRAL_HOLE_DIAMETER)
s3d.chamfer(body, CHAMFER_DISTANCE, angle=30)
slot_profile = s3d.poly([
    (-SLOT_WIDTH / 2, -SLOT_HEIGHT / 2),
    (SLOT_WIDTH / 2, -SLOT_HEIGHT / 2),
    s3d.arc(center=(SLOT_WIDTH / 2, 0), r=SLOT_HEIGHT / 2, start=-90, end=90),
    (-SLOT_WIDTH / 2, SLOT_HEIGHT / 2),
    s3d.arc(center=(-SLOT_WIDTH / 2, 0), r=SLOT_HEIGHT / 2, start=90, end=270),
])
s3d.pocket(body, slot_profile, depth=SLOT_DEPTH, on=body.face("top"))