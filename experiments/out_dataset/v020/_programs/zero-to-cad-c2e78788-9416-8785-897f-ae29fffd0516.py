import sand3d as s3d

VERTICAL_LEG_LENGTH = 70.0
HORIZONTAL_LEG_LENGTH = 60.0
LEG_WIDTH = 20.0
EXTRUSION_DEPTH = 5.0
INNER_FILLET_RADIUS = 9.0
HOLE_DIAMETER = 6.0
POCKET_WIDTH = 20.0
POCKET_LENGTH = 10.0
POCKET_OFFSET = 15.0
POCKET_DEPTH = 3.0

profile = s3d.poly([
    (-21, -35), (21, -35),
    s3d.arc((21, -26), 9, -90, 0),
    (30, -24), s3d.arc((21, -24), 9, 0, 90),
    (-1, -15), s3d.arc((-1, -6), 9, -90, -180),
    (-10, 26), s3d.arc((-19, 26), 9, 0, 90),
    (-21, 35), s3d.arc((-21, 26), 9, 90, 180),
    (-30, -26), s3d.arc((-21, -26), 9, 180, 270)
])
bracket = s3d.extrude("LBracket", profile, EXTRUSION_DEPTH)
s3d.hole(bracket, HOLE_DIAMETER, on=s3d.Frame((-20, 0, EXTRUSION_DEPTH)))
s3d.pocket(bracket, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=s3d.Frame((0, -25, EXTRUSION_DEPTH)))