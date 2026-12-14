import sand3d as s3d

BRACKET_LENGTH = 60.0
BRACKET_WIDTH = 30.0
BRACKET_THICKNESS = 8.0
FLANGE_THICKNESS = 12.0
STUD_DIAMETER = 8.0
STUD_HEIGHT = 10.0
TRIANGLE_BASE = 20.0
CHAMFER_DISTANCE = 1.0
MOUNTING_HOLE_DIA = 4.0
MOUNTING_HOLE_SPACING = 20.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_SPACING = 15.0

body = s3d.extrude("bracket", s3d.poly([(-30, -15), (30, -15), (30, 26), (29, 27), (-29, 27), (-30, 26)]), BRACKET_THICKNESS)
stud = s3d.at(s3d.cylinder("stud", STUD_DIAMETER, STUD_HEIGHT), z=BRACKET_THICKNESS)
s3d.join(body, stud)
triangle = s3d.at(s3d.extrude("triangle cutter", s3d.polygon(3, TRIANGLE_BASE), 12), x=15, y=0, z=-2, rz=90)
s3d.cut(body, triangle)
side = s3d.Frame((0, 23, 4), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(body, MOUNTING_HOLE_DIA, depth=20, on=s3d.grid(2, 1, MOUNTING_HOLE_SPACING, on=side))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, 4, RIB_HEIGHT), on=s3d.grid(5, 1, RIB_SPACING), y=-17, z=1)
s3d.join(body, ribs)