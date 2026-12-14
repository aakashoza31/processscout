import sand3d as s3d

BASE_RADIUS = 12.5
BORE_RADIUS = 3.1
TOOTH_COUNT = 12
THICKNESS = 10.0
# Four vertices of one tooth outline, in millimetres from the source sketch.
TOOTH_PROFILE = [(7.14, 10.26), (8.84, 14.55), (7.08, 15.49), (4.48, 11.67)]

gear = s3d.cylinder("Gear", 2 * BASE_RADIUS, THICKNESS)
tooth = s3d.extrude("tooth", s3d.poly(TOOTH_PROFILE), THICKNESS)
s3d.join(gear, s3d.at(tooth, on=s3d.ring(TOOTH_COUNT, 0)))
s3d.hole(gear, 2 * BORE_RADIUS)