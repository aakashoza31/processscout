import sand3d as s3d

OUTER_WIDTH = 60
OUTER_HEIGHT = 30
LENGTH = 80
FLANGE_THICKNESS = 8
WEB_THICKNESS = 5
POCKET_DEPTH = 4
POCKET_WIDTH = 20
POCKET_LENGTH = 60
HOLE_DIAMETER = 6
HOLE_SPACING = 20
CHAMFER_DISTANCE = 1

part = s3d.box("bottom_flange", OUTER_WIDTH, LENGTH, FLANGE_THICKNESS)
top = s3d.at(s3d.box("top_flange", OUTER_WIDTH, LENGTH, FLANGE_THICKNESS), z=OUTER_HEIGHT-FLANGE_THICKNESS)
web = s3d.at(s3d.box("web", WEB_THICKNESS, LENGTH, OUTER_HEIGHT-2*FLANGE_THICKNESS), z=FLANGE_THICKNESS)
s3d.join(part, top, web)
s3d.pocket(part, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=part.face("top"))
s3d.pocket(part, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=part.face("bottom"))
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING).move(z=OUTER_HEIGHT))
s3d.hole(part, HOLE_DIAMETER, on=s3d.Frame((0, LENGTH, OUTER_HEIGHT/2), normal=(0,1,0)))
s3d.chamfer(part, CHAMFER_DISTANCE, edges="side")