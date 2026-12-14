import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 8.0
RING_OUTER_DIA = 30.0
RING_INNER_DIA = 22.0
RING_HEIGHT = 20.0
SPLIT_GAP = 4.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 40.0
FILLET_RADIUS = 4.0

base = s3d.extrude("ParametricBracket", s3d.rect(BASE_WIDTH, BASE_LENGTH, r=FILLET_RADIUS), BASE_THICKNESS)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
ring_y = BASE_WIDTH / 2 - RING_OUTER_DIA / 2
ring = s3d.at(s3d.tube("Ring", RING_OUTER_DIA, RING_INNER_DIA, RING_HEIGHT), y=ring_y, z=BASE_THICKNESS)
slot = s3d.at(s3d.box("Split", SPLIT_GAP, RING_OUTER_DIA + BASE_THICKNESS, RING_HEIGHT), y=ring_y, z=BASE_THICKNESS)
s3d.cut(ring, slot)
s3d.join(base, ring)