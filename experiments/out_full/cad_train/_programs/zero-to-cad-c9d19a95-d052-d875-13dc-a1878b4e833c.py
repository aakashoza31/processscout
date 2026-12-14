import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 50.0
THICKNESS = 10.0
COUNTERBORE_DIAMETER = 30.0
COUNTERBORE_DEPTH = 6.0
KNURL_HEIGHT = 1.5
KNURL_WIDTH = 2.0
KNURL_COUNT = 12
CHAMFER_DISTANCE = 1.0

base = s3d.revolve("base", [(39.0, 0.0), (40.0, 1.0), (40.0, 9.0), (39.0, 10.0), (26.0, 10.0), (25.0, 9.0), (25.0, 1.0), (26.0, 0.0)])
tooth = s3d.box("knurl_tooth", KNURL_WIDTH, THICKNESS, KNURL_HEIGHT)
teeth = s3d.at(tooth, on=s3d.ring(KNURL_COUNT, 40.75), z=0.0)
s3d.join(base, teeth)