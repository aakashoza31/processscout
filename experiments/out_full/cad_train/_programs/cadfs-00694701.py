import sand3d as s3d
import math

INNER_RADIUS = 42.5
OUTER_RADIUS = 46.5
RING_THICKNESS = 3.0
RING_BOTTOM = 25.0
SLIT_WIDTH = 2.59
SLIT_LENGTH = OUTER_RADIUS * 2.0
SLIT_ANGLE = math.degrees(math.radians(45.0))
RADIAL_CLEARANCE = 2.0

ring = s3d.tube("Ring", OUTER_RADIUS * 2, INNER_RADIUS * 2, RING_THICKNESS)
ring = s3d.at(ring, z=RING_BOTTOM)
slit = s3d.box("Radial slit", SLIT_LENGTH, SLIT_WIDTH, RING_THICKNESS + 2 * RADIAL_CLEARANCE)
slit = s3d.at(slit, x=SLIT_LENGTH / 2 * math.cos(math.radians(SLIT_ANGLE)), y=SLIT_LENGTH / 2 * math.sin(math.radians(SLIT_ANGLE)), z=RING_BOTTOM + RING_THICKNESS / 2, rz=SLIT_ANGLE)
s3d.cut(ring, slit)