import sand3d as s3d

HEIGHT = 80.0
LOWER_RADIUS = 15.0
TOP_RADIUS = 20.0
HOLE_RADIUS = 3.75
HOLE_DEPTH = 25.0
HOLE_BOTTOM = HEIGHT - HOLE_DEPTH
LOWER_ARC_MID_RADIUS = 10.81
MIDDLE_ARC_MID_RADIUS = 19.94
WAIST_ARC_MID_RADIUS = 10.87
UPPER_ARC_MID_RADIUS = 19.89

body = s3d.revolve("RevolvedPart", s3d.poly([
    (0, 0),
    (LOWER_RADIUS, 0),
    s3d.arc(through=(LOWER_ARC_MID_RADIUS, 10), to=(LOWER_RADIUS, 20)),
    s3d.arc(through=(MIDDLE_ARC_MID_RADIUS, 30), to=(LOWER_RADIUS, 40)),
    s3d.arc(through=(WAIST_ARC_MID_RADIUS, 50), to=(LOWER_RADIUS, 60)),
    s3d.arc(through=(UPPER_ARC_MID_RADIUS, 70), to=(LOWER_RADIUS, HEIGHT)),
    (TOP_RADIUS, HEIGHT),
    (0, HEIGHT),
]))
s3d.hole(body, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=body.face("top"))