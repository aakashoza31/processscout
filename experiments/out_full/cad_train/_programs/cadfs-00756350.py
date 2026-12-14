import sand3d as s3d

SIDE = 120.65
THICKNESS = 2
CORNER_RADIUS = 6.35
PLANE_OFFSET = 25.4

plate = s3d.extrude("Rounded plate", s3d.rect(SIDE, SIDE, r=CORNER_RADIUS), THICKNESS)
s3d.at(plate, z=0)
