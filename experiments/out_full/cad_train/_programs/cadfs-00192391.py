import sand3d as s3d
import math

OUTER_RADIUS = 25.0
ROOT_RADIUS = 22.5
BORE_RADIUS = 20.0
THICKNESS = 15.0
TOOTH_COUNT = 50
TOOTH_PITCH = 2.0 * math.pi / TOOTH_COUNT
TOOTH_TOP_HALF_ANGLE = math.radians(1.146)

ring = s3d.cylinder("Toothed ring", 2 * ROOT_RADIUS, THICKNESS)
tooth = s3d.extrude("Tooth", s3d.poly([
    (ROOT_RADIUS * math.cos(TOOTH_PITCH / 2), -ROOT_RADIUS * math.sin(TOOTH_PITCH / 2)),
    (OUTER_RADIUS * math.cos(TOOTH_TOP_HALF_ANGLE), -OUTER_RADIUS * math.sin(TOOTH_TOP_HALF_ANGLE)),
    (OUTER_RADIUS * math.cos(TOOTH_TOP_HALF_ANGLE), OUTER_RADIUS * math.sin(TOOTH_TOP_HALF_ANGLE)),
    (ROOT_RADIUS * math.cos(TOOTH_PITCH / 2), ROOT_RADIUS * math.sin(TOOTH_PITCH / 2)),
]), THICKNESS)
tooth_copies = s3d.at(tooth, on=s3d.ring(TOOTH_COUNT, 0))
s3d.join(ring, tooth_copies)
s3d.hole(ring, 2 * BORE_RADIUS)