import sand3d as s3d

BASE_HEIGHT = 30.0
BASE_RADIUS = 25.0
BASE_THICKNESS = 5.0
LIP_HEIGHT = 10.0
LIP_RADIUS = 20.0
CHAMFER = 0.8
INSERT_OUTER_DIA = 12.0
INSERT_INNER_DIA = 8.0
INSERT_DEPTH = 15.0
STUD_DIA = 6.0
STUD_LENGTH = 12.0
STUD_HOLE_DIA = 3.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 40.0
MOUNT_HOLE_OFFSET = 10.0

STEM_HEIGHT = BASE_HEIGHT - LIP_HEIGHT

body = s3d.cylinder("ValveBracket", 2 * BASE_THICKNESS, STEM_HEIGHT)
lip = s3d.at(s3d.cylinder("Lip", 2 * LIP_RADIUS, LIP_HEIGHT), z=STEM_HEIGHT)
s3d.chamfer(lip, CHAMFER, edges="top", angle=45)
s3d.join(body, lip)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(y=MOUNT_HOLE_OFFSET))
studs = s3d.at(s3d.cylinder("Stud", STUD_DIA, STUD_LENGTH), on=s3d.ring(2, BASE_RADIUS - STUD_LENGTH / 2), z=BASE_HEIGHT)
s3d.join(body, studs)
s3d.hole(body, STUD_HOLE_DIA, on=s3d.ring(2, BASE_RADIUS - STUD_LENGTH / 2).move(z=BASE_HEIGHT), depth=STUD_LENGTH)
