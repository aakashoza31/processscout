import sand3d as s3d

PROFILE_SPACING = 10.0
BASE_WIDTH = 35.0
BASE_THICKNESS = 1.0

base = s3d.box("SquareBase", BASE_WIDTH, BASE_WIDTH, BASE_THICKNESS)
sections = [
    s3d.at(s3d.circle(d), z=z)
    for d, z in [(30.0, 0.0), (25.0, 10.0), (20.0, 20.0), (15.0, 30.0), (10.0, 40.0)]
]
loft = s3d.loft("Loft", *sections)
s3d.join(base, loft)