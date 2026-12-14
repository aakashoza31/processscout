import sand3d as s3d

SIDE = 75.0
DEPTH = 75.0
NOTCH_SIDE = 25.0
NOTCH_DEPTH = 25.0

body = s3d.box("Part", SIDE, SIDE, DEPTH)
tool = s3d.box("Cutout", NOTCH_SIDE, NOTCH_SIDE, NOTCH_DEPTH)
corners = [
    s3d.Frame((-25, -25, 0)), s3d.Frame((-25, 25, 0)),
    s3d.Frame((25, -25, 0)), s3d.Frame((25, 25, 0)),
    s3d.Frame((-25, -25, 50)), s3d.Frame((-25, 25, 50)),
    s3d.Frame((25, -25, 50)), s3d.Frame((25, 25, 50)),
]
s3d.cut(body, s3d.at(tool, on=corners))
