import sand3d as s3d

OUTER_DIAMETER = 80.0
RING_THICKNESS = 10.0
RING_WIDTH = 8.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 12.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 6.0
CHAMFER_SIZE = 0.5
THREAD_PITCH = 1.0
THREAD_DEPTH = HOLE_DEPTH - 1.0
THREAD_PROFILE_WIDTH = 0.8
THREAD_PROFILE_HEIGHT = 0.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - RING_THICKNESS
slot_center_y = inner_radius - SLOT_HEIGHT / 2
hole_location_x = outer_radius - RING_THICKNESS / 2

base = s3d.extrude("base", s3d.circle(OUTER_DIAMETER), RING_WIDTH)
s3d.hole(base, inner_radius * 2)
slot = s3d.extrude("slot", s3d.poly([(-SLOT_WIDTH / 2, slot_center_y - SLOT_HEIGHT / 2), (SLOT_WIDTH / 2, slot_center_y - SLOT_HEIGHT / 2), s3d.arc(center=(SLOT_WIDTH / 2, slot_center_y), r=SLOT_HEIGHT / 2, start=-90, end=90), (-SLOT_WIDTH / 2, slot_center_y + SLOT_HEIGHT / 2)]), RING_WIDTH)
s3d.cut(base, slot)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=(hole_location_x, 0, RING_WIDTH))
s3d.chamfer(base, CHAMFER_SIZE, edges="top")