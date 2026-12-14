import sand3d as s3d
OUTER_RADIUS = 100.0
BASE_THICKNESS = 4.0
EMBOSS_HEIGHT = 4.0
CENTER_HOLE_RADIUS = 2.0
POINTER_RADIUS = 10.0
POINTER_TIP_Y = 93.0
POINTER_HALF_WIDTH = 2.0

plate = s3d.cylinder("plate", 2 * OUTER_RADIUS, BASE_THICKNESS)
pointer_profile = s3d.poly([
    (-POINTER_RADIUS, 0),
    (-POINTER_HALF_WIDTH, POINTER_TIP_Y - POINTER_HALF_WIDTH),
    s3d.arc(center=(0, POINTER_TIP_Y - POINTER_HALF_WIDTH), r=POINTER_HALF_WIDTH, start=180, end=0),
    (POINTER_RADIUS, 0),
])
pointer = s3d.extrude("pointer", pointer_profile, EMBOSS_HEIGHT)
pointer = s3d.at(pointer, z=BASE_THICKNESS)
s3d.join(plate, pointer)
s3d.hole(plate, 2 * CENTER_HOLE_RADIUS)