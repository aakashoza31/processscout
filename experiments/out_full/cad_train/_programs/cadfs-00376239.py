import sand3d as s3d

OUTER_RADIUS = 22.733
ROOT_RADIUS = 22.225
THICKNESS = 6.35
HOLE_RADIUS = 1.27
TOOTH_COUNT = 70
SAMPLES_PER_TOOTH = 4

wheel = s3d.extrude("Wheel", s3d.polygon(TOOTH_COUNT, OUTER_RADIUS * 2), THICKNESS)
s3d.hole(wheel, HOLE_RADIUS * 2)
s3d.at(wheel, z=0)