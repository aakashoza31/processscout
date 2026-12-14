import sand3d as s3d

OUTER_DIAMETER = 80.0
HEIGHT = 30.0
WALL_THICKNESS = 5.0
LIP_THICKNESS = 2.0
LIP_HEIGHT = 5.0
RIB_COUNT = 4
RIB_WIDTH = 3.0
RIB_HEIGHT = 12.0
RIB_LENGTH = 15.0
BLIND_HOLE_DIAMETER = 6.0
BLIND_HOLE_DEPTH = 15.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
lip_radius = outer_radius + LIP_THICKNESS
rib_center_radius = inner_radius + RIB_WIDTH / 2

body = s3d.cylinder("body", OUTER_DIAMETER, HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity", inner_radius * 2, HEIGHT), z=WALL_THICKNESS)
s3d.cut(body, cavity)
lip = s3d.at(s3d.cylinder("lip", lip_radius * 2, LIP_HEIGHT), z=HEIGHT)
s3d.fillet(lip, FILLET_RADIUS)
s3d.join(body, lip)
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_LENGTH)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center_radius), z=HEIGHT + LIP_HEIGHT - RIB_LENGTH / 2)
s3d.join(body, ribs)
s3d.hole(body, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH + WALL_THICKNESS, on=body.face("top"))