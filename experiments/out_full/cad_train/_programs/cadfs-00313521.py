import sand3d as s3d

WIDTH = 88.9
HEIGHT = 63.5
DEPTH = 25.4

plate = s3d.extrude("ExtrudedProfile", s3d.poly([
    (-44.45, 31.75),
    (-44.45, -31.75),
    (44.45, -31.75),
    (44.45, 31.75),
    (19.05, 31.75),
    (0, -0.159),
    (-19.05, 31.75),
]), DEPTH)