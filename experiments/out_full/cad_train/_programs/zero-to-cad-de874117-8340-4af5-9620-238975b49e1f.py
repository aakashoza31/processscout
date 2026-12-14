import sand3d as s3d

CLIP_LENGTH = 80.0
CLIP_WIDTH = 30.0
BASE_THICKNESS = 5.0
BASE_CORNER_RADIUS = 2.0
LEG_HEIGHT = 30.0
LEG_THICKNESS = 6.0
LEG_SPACING = 20.0
LEG_CHAMFER = 0.8
RIB_THICKNESS = 2.0
RIB_HEIGHT = 10.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 10.0

leg_x = CLIP_WIDTH / 2 - LEG_SPACING / 2 - LEG_THICKNESS / 2
base = s3d.extrude("base", s3d.rect(CLIP_LENGTH, CLIP_WIDTH, r=BASE_CORNER_RADIUS), BASE_THICKNESS)
legs = s3d.at(s3d.extrude("legs", s3d.rect(LEG_THICKNESS, LEG_HEIGHT, chamfer=LEG_CHAMFER), BASE_THICKNESS), on=[s3d.Frame((-leg_x, 0, 0)), s3d.Frame((leg_x, 0, 0))])
s3d.join(base, legs)
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, LEG_SPACING, RIB_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.Frame((0, 0, BASE_THICKNESS + RIB_HEIGHT)))