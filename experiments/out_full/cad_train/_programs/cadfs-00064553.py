import sand3d as s3d

LENGTH = 470
WIDTH = 15
HEIGHT = 240
LOWER_HEIGHT = 230

profile = s3d.poly([
    (0, -WIDTH / 2),
    (0, WIDTH / 2),
    (-LOWER_HEIGHT, WIDTH / 2),
    (-HEIGHT, WIDTH / 2 - 10),
    (-HEIGHT, -WIDTH / 2),
])
part = s3d.extrude("ExtrudedProfile", profile, LENGTH)
part = s3d.at(part, ry=90, x=-LENGTH / 2)
