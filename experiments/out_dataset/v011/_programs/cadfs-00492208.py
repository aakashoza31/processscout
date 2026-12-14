import sand3d as s3d

SECTION_HALF_WIDTH = 1.25
SECTION_BASE_RADIUS = 6.0
SIDE_HEIGHT = 0.2
AXIS_LENGTH = 23.49

# Rounded section-boundary coordinates for the straight sides and the three measured arc runs.
section = s3d.poly([
    (SECTION_BASE_RADIUS, -SECTION_HALF_WIDTH),
    (SECTION_BASE_RADIUS, SECTION_HALF_WIDTH),
    (SECTION_BASE_RADIUS + SIDE_HEIGHT, SECTION_HALF_WIDTH),
    s3d.arc(through=(6.81, 0.74), to=(6.43, 0.04)),
    s3d.arc(through=(6.4, 0.0), to=(6.43, -0.04)),
    s3d.arc(through=(6.81, -0.74), to=(SECTION_BASE_RADIUS + SIDE_HEIGHT, -SECTION_HALF_WIDTH)),
])
ring = s3d.revolve("RevolvedSection", section)
s3d.transform(ring, ry=90, z=SECTION_BASE_RADIUS + 0.825)
