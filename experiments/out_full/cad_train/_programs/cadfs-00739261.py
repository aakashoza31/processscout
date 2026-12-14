import sand3d as s3d

LENGTH = 127
LOWER_HEIGHT = 25.4
TOP_HEIGHT = 58.7502
TOP_INSET = 33.3502
EXTRUSION_DEPTH = 47.625

profile = [
    (LENGTH / 2, 0),
    (-LENGTH / 2, 0),
    (-LENGTH / 2, LOWER_HEIGHT),
    (-LENGTH / 2 + TOP_INSET, TOP_HEIGHT),
    (LENGTH / 2 - TOP_INSET, TOP_HEIGHT),
    (LENGTH / 2, LOWER_HEIGHT),
]
part = s3d.extrude("ExtrudedProfile", s3d.poly(profile), EXTRUSION_DEPTH)