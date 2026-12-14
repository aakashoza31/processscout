import sand3d as s3d

OUTER_RADIUS = 38.1
HOLE_RADIUS = 3.81
THICKNESS = 12.7

part = s3d.extrude("ParametricDisk", s3d.circle(OUTER_RADIUS * 2), THICKNESS, both=True)
s3d.hole(part, HOLE_RADIUS * 2)
s3d.at(part, z=THICKNESS / 2)