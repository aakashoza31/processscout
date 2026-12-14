import sand3d as s3d

BODY_RADIUS = 23.8
BODY_HEIGHT = 25.4
ROOT_RADIUS = 19.58
TOOTH_COUNT = 24
HUB_RADIUS = 10.61
HUB_HEIGHT = 9.525
AXIAL_HOLE_RADIUS = 1.905
RADIAL_HOLE_RADIUS = 2.15
RADIAL_HOLE_HEIGHT = 30.1625
TOOTH_HALF_CHORD = 2.19
ROOT_HALF_CHORD = 0.545

body = s3d.cylinder("GearBody", ROOT_RADIUS * 2, BODY_HEIGHT)
tooth = s3d.extrude("Tooth", s3d.poly([(ROOT_RADIUS * 0.96, -ROOT_HALF_CHORD), (BODY_RADIUS, -TOOTH_HALF_CHORD), (BODY_RADIUS, TOOTH_HALF_CHORD), (ROOT_RADIUS * 0.96, ROOT_HALF_CHORD)]), BODY_HEIGHT)
s3d.join(body, s3d.at(tooth, on=s3d.ring(TOOTH_COUNT, 0)))
hub = s3d.at(s3d.cylinder("Hub", HUB_RADIUS * 2, HUB_HEIGHT), z=BODY_HEIGHT)
s3d.hole(body, AXIAL_HOLE_RADIUS * 2)
s3d.hole(hub, AXIAL_HOLE_RADIUS * 2)
radial_tool = s3d.at(s3d.cylinder("RadialHole", RADIAL_HOLE_RADIUS * 2, HUB_RADIUS * 2 + 2), x=-(HUB_RADIUS + 1), z=RADIAL_HOLE_HEIGHT, ry=90)
s3d.cut(hub, radial_tool)