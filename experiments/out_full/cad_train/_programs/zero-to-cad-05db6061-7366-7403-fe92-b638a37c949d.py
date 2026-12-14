import sand3d as s3d

FRAME_WIDTH = 80.0
FRAME_HEIGHT = 60.0
FRAME_THICKNESS = 8.0
LATCH_WIDTH = 20.0
LATCH_HEIGHT = 10.0
LATCH_THICKNESS = 5.0
STUD_DIAMETER = 6.0
STUD_HEIGHT = 5.0
STUD_SPACING = 25.0
EDGE_CHAMFER = 1.0
POCKET_DEPTH = 2.0

base = s3d.extrude("BasePlate", s3d.rect(FRAME_WIDTH, FRAME_HEIGHT, chamfer=EDGE_CHAMFER), FRAME_THICKNESS)
s3d.hole(base, LATCH_WIDTH, depth=POCKET_DEPTH, on=s3d.Frame((0, 0, FRAME_THICKNESS)))
latch = s3d.extrude("Latch", s3d.rect(LATCH_WIDTH, LATCH_HEIGHT, chamfer=EDGE_CHAMFER), LATCH_THICKNESS)
latch = s3d.at(latch, z=FRAME_THICKNESS)
s3d.join(base, latch)
studs = s3d.at(s3d.cylinder("Stud", STUD_DIAMETER, STUD_HEIGHT), on=s3d.ring(6, STUD_SPACING))
center_stud = s3d.cylinder("CenterStud", STUD_DIAMETER, STUD_HEIGHT)
s3d.join(base, studs, center_stud)