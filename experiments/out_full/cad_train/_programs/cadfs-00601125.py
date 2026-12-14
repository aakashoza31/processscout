import sand3d as s3d

OUTER_WIDTH = 110.0
OUTER_HEIGHT = 125.0
INNER_WIDTH = 100.0
INNER_HEIGHT = 105.0
DEPTH = 150.0
EXTRUSION_OFFSET = 25.0
NOTCH_WIDTH = 8.0
NOTCH_HEIGHT = 4.0
NOTCH_DEPTH = 25.0

body = s3d.box("Body", OUTER_WIDTH, OUTER_HEIGHT, DEPTH)
cavity = s3d.at(s3d.box("Cavity", INNER_WIDTH, INNER_HEIGHT, DEPTH + 2.0), z=-1.0)
s3d.cut(body, cavity)
notch = s3d.box("Notch", NOTCH_WIDTH, NOTCH_HEIGHT, NOTCH_DEPTH)
notches = s3d.at(notch, on=[s3d.Frame((-40.0, INNER_HEIGHT / 2.0 + NOTCH_HEIGHT / 2.0, DEPTH - NOTCH_DEPTH)), s3d.Frame((-5.0, INNER_HEIGHT / 2.0 + NOTCH_HEIGHT / 2.0, DEPTH - NOTCH_DEPTH)), s3d.Frame((30.0, INNER_HEIGHT / 2.0 + NOTCH_HEIGHT / 2.0, DEPTH - NOTCH_DEPTH))])
s3d.cut(body, notches)