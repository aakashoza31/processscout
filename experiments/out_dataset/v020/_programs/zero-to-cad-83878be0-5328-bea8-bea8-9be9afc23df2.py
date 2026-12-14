import sand3d as s3d

TUBE_LENGTH = 80.0
OUTER_RADIUS = 20.0
WALL_THICKNESS = 2.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
SLIT_WIDTH = 2.0
FILLET_RADIUS = 0.5

profile = s3d.poly([
    (INNER_RADIUS, 0),
    (OUTER_RADIUS, 0),
    s3d.arc(center=(-137.5, TUBE_LENGTH / 2), r=162.5, start=-14.25, end=14.25),
    (INNER_RADIUS, TUBE_LENGTH),
    s3d.arc(center=(175.5, TUBE_LENGTH / 2), r=162.5, start=165.75, end=194.25),
])
tube = s3d.revolve("Tube", profile)
slit = s3d.at(s3d.box("SlitCutter", SLIT_WIDTH, OUTER_RADIUS * 2 + 2, TUBE_LENGTH + 2), x=OUTER_RADIUS - SLIT_WIDTH / 2, z=TUBE_LENGTH / 2)
tube = s3d.cut(tube, slit)
s3d.fillet(tube, FILLET_RADIUS)