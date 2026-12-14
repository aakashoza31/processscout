import sand3d as s3d

PLATE_WIDTH = 80
PLATE_HEIGHT = 60
PLATE_THICKNESS = 8
CHAMFER = 0.8
EDGE_MARGIN = 5
KNURL_SPACING = 6
KNURL_DIA = 3
KNURL_HEIGHT = 2
HOLE_DIA = 4
TAP_DIA = 7
TAP_ANGLE = 90
HOLE_SPACING = 30

plate = s3d.extrude("wall_mount_support", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=CHAMFER), PLATE_THICKNESS)
knurls = s3d.at(s3d.cylinder("knurl", KNURL_DIA, KNURL_HEIGHT), on=s3d.grid(7, 6, KNURL_SPACING, KNURL_SPACING).move(x=-20, y=-16), z=PLATE_THICKNESS)
s3d.join(plate, knurls)
s3d.hole(plate, HOLE_DIA, csk=(TAP_DIA, TAP_ANGLE), on=[(-2, -16), (-2, 14)])