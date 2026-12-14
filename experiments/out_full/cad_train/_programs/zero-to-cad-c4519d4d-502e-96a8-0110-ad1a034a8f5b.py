import sand3d as s3d

BODY_DIAMETER = 60.0
BODY_HEIGHT = 40.0
FLANGE_WIDTH = 30.0
FLANGE_THICKNESS = 5.0
POCKET_DIAMETER = 15.0
POCKET_DEPTH = 8.0
THREAD_DIA = 6.0
THREAD_LENGTH = 30.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 12.0
RIB_SPACING = 15.0

body_radius = BODY_DIAMETER / 2
body = s3d.revolve("body", s3d.poly([(body_radius - CHAMFER_DISTANCE, 0), (body_radius, CHAMFER_DISTANCE), (body_radius, BODY_HEIGHT - FILLET_RADIUS), s3d.arc(center=(body_radius - FILLET_RADIUS, BODY_HEIGHT - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90), (0, BODY_HEIGHT), (0, 0)]))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_WIDTH), on=s3d.grid(3, 1, RIB_SPACING), y=-FLANGE_THICKNESS / 2, z=BODY_HEIGHT)
s3d.join(body, ribs)
top = s3d.Frame((0, -FLANGE_THICKNESS / 2, BODY_HEIGHT))
s3d.hole(body, POCKET_DIAMETER, depth=POCKET_DEPTH, on=top)
side = s3d.Frame((body_radius, 0, BODY_HEIGHT / 2), normal=(1, 0, 0))
s3d.hole(body, THREAD_DIA, depth=THREAD_LENGTH, on=side)
