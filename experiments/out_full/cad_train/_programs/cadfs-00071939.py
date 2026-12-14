import sand3d as s3d

OUTER_RADIUS = 67
INNER_RADIUS = 59.6
RING_DEPTH = 7.5
GROOVE_INNER_RADIUS = 63.125
GROOVE_OUTER_RADIUS = 63.875
GROOVE_DEPTH = 1.5
TOOTH_ROOT_RADIUS = 59.4
TOOTH_TIP_RADIUS = 61
TOOTH_ROOT_HALF_WIDTH = 0.675
TOOTH_TIP_HALF_WIDTH = 0.15
TOOTH_COUNT = 240
TOOTH_DEPTH = 6.5
POINTER_BOTTOM_Y = 45
POINTER_TOP_Y = 62.32
POINTER_HALF_WIDTH = 9.21
POINTER_DEPTH = 2

ring = s3d.cylinder("Ring", 2 * OUTER_RADIUS, RING_DEPTH)
s3d.hole(ring, 2 * INNER_RADIUS)
groove = s3d.tube("Groove", 2 * GROOVE_OUTER_RADIUS, 2 * GROOVE_INNER_RADIUS, GROOVE_DEPTH)
groove = s3d.at(groove, z=RING_DEPTH - GROOVE_DEPTH)
s3d.cut(ring, groove)

# The evenly spaced teeth are a circular pattern of radial profile cutters.
tooth = s3d.extrude("Tooth cutter", s3d.poly([(TOOTH_TIP_RADIUS, TOOTH_TIP_HALF_WIDTH), (TOOTH_ROOT_RADIUS, TOOTH_ROOT_HALF_WIDTH), (TOOTH_ROOT_RADIUS, -TOOTH_ROOT_HALF_WIDTH), (TOOTH_TIP_RADIUS, -TOOTH_TIP_HALF_WIDTH)]), TOOTH_DEPTH + 1)
tooth = s3d.at(tooth, z=RING_DEPTH - TOOTH_DEPTH)
s3d.cut(ring, s3d.at(tooth, on=s3d.ring(TOOTH_COUNT, 0)))

pointer = s3d.extrude("Index", s3d.poly([(-POINTER_HALF_WIDTH, POINTER_TOP_Y), (POINTER_HALF_WIDTH, POINTER_TOP_Y), (0, POINTER_BOTTOM_Y)]), POINTER_DEPTH)
pointer = s3d.at(pointer, z=RING_DEPTH - POINTER_DEPTH)
s3d.join(ring, pointer)
s3d.at(ring, z=0)