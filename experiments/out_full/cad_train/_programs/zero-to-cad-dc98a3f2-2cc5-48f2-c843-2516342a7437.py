import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 15.0
HEIGHT = 35.0
FLANGE_EXTRA_RADIUS = 10.0
FLANGE_THICKNESS = 5.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 12.0
RIB_DEPTH = 4.0
CHAMFER_DIM = 1.5
BOLT_HOLE_DIA = 4.0
BOLT_CIRCLE_OFFSET = 6.0

FLANGE_RADIUS = OUTER_RADIUS + FLANGE_EXTRA_RADIUS
BOLT_RADIUS = OUTER_RADIUS - BOLT_CIRCLE_OFFSET
FLANGE_STRAIGHT_HEIGHT = FLANGE_THICKNESS - CHAMFER_DIM
CHAMFER_TOP_RADIUS = FLANGE_RADIUS - CHAMFER_DIM

body = s3d.cylinder("body", OUTER_RADIUS * 2, HEIGHT)
s3d.hole(body, INNER_RADIUS * 2)

straight = s3d.at(s3d.cylinder("flange straight", FLANGE_RADIUS * 2, FLANGE_STRAIGHT_HEIGHT), z=HEIGHT)
taper = s3d.at(s3d.cone("flange chamfer", FLANGE_RADIUS * 2, CHAMFER_DIM, d2=CHAMFER_TOP_RADIUS * 2), z=HEIGHT + FLANGE_STRAIGHT_HEIGHT)
s3d.join(body, straight, taper)

rib_profile = s3d.rect(RIB_WIDTH, RIB_DEPTH)
rib0 = s3d.at(s3d.extrude("rib relief", rib_profile, RIB_HEIGHT), x=INNER_RADIUS - RIB_DEPTH / 2, y=-RIB_DEPTH / 2, z=(HEIGHT - RIB_HEIGHT) / 2)
rib90 = s3d.at(s3d.extrude("rib relief", rib_profile, RIB_HEIGHT), x=0, y=-RIB_DEPTH / 2, z=(HEIGHT - RIB_HEIGHT) / 2, rz=90)
s3d.cut(body, rib0, rib90)

bolt_tool = s3d.cylinder("bolt bore", BOLT_HOLE_DIA, OUTER_RADIUS * 2 + 2)
bolt_frames = s3d.ring(6, BOLT_RADIUS).turn(ry=90)
s3d.cut(body, s3d.at(bolt_tool, on=bolt_frames, x=0, y=0, z=0))