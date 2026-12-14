import sand3d as s3d

HEIGHT = 300
BOTTOM_WIDTH = 420
ARC_RADIUS = 300
TOP_FLAT = 120
DEPTH = 120
POCKET_X = -231.78
POCKET_Y = 145.41
POCKET_RADIUS = 82.7
POCKET_DEPTH = 25

body = s3d.extrude("ExtrudedProfile", s3d.poly([(210, -150), (210, 150), (90, 150), s3d.arc(center=(90, -150), r=ARC_RADIUS, start=90, end=180)]), DEPTH)
s3d.hole(body, POCKET_RADIUS * 2, on=(POCKET_X + 210, POCKET_Y - 150, DEPTH), depth=POCKET_DEPTH)