import sand3d as s3d

PLATE_HALF_WIDTH = 12.5
PLATE_HALF_LENGTH = 40.0
PLATE_THICKNESS = 10.0
OUTER_CORNER_RADIUS = 5.0
EDGE_CHAMFER = 0.5
SLOT_INNER_RADIUS = 4.2
SLOT_OUTER_RADIUS = 7.2
SLOT_END_OFFSET = 15.0
SLOT_DEPTH = 5.0
MOUNT_HOLE_RADIUS = 3.5
MOUNT_HOLE_Y = -32.0

plate = s3d.extrude("Plate", s3d.rect(2 * PLATE_HALF_WIDTH, 2 * PLATE_HALF_LENGTH, r=OUTER_CORNER_RADIUS), PLATE_THICKNESS)
s3d.chamfer(plate, EDGE_CHAMFER, edges="top bottom")
outer_slot = s3d.poly([
    s3d.arc(center=(0, SLOT_END_OFFSET), r=SLOT_OUTER_RADIUS, start=0, end=180),
    s3d.arc(center=(0, -SLOT_END_OFFSET), r=SLOT_OUTER_RADIUS, start=180, end=360),
])
s3d.pocket(plate, outer_slot, depth=SLOT_DEPTH)
inner_slot = s3d.poly([
    s3d.arc(center=(0, SLOT_END_OFFSET), r=SLOT_INNER_RADIUS, start=0, end=180),
    s3d.arc(center=(0, -SLOT_END_OFFSET), r=SLOT_INNER_RADIUS, start=180, end=360),
])
s3d.pocket(plate, inner_slot)
s3d.hole(plate, 2 * MOUNT_HOLE_RADIUS, on=(0, MOUNT_HOLE_Y))
s3d.chamfer(plate, EDGE_CHAMFER, edges="top bottom")