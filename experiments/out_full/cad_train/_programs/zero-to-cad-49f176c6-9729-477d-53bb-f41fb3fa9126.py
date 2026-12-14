import sand3d as s3d

BASE_RADIUS = 40.0
SHEET_THICKNESS = 2.0
RIM_WIDTH = 10.0
LIP_HEIGHT = 8.0
TOP_FILLET = 2.0
CENTRAL_PAD_RADIUS = 12.0
CENTRAL_PAD_HEIGHT = 4.0
HOLE_DIAMETER = 8.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
RIB_COUNT = 4
OUTER_RADIUS = BASE_RADIUS + RIM_WIDTH
RIM_HEIGHT = SHEET_THICKNESS + LIP_HEIGHT

part = s3d.cylinder("Cap", 2 * OUTER_RADIUS, SHEET_THICKNESS)
rim = s3d.extrude("Raised rim", s3d.circle(2 * OUTER_RADIUS), RIM_HEIGHT)
s3d.hole(rim, 2 * BASE_RADIUS)
s3d.at(rim, z=SHEET_THICKNESS)
s3d.join(part, rim)
pad = s3d.at(s3d.cylinder("Central pad", 2 * CENTRAL_PAD_RADIUS, CENTRAL_PAD_HEIGHT), z=SHEET_THICKNESS)
s3d.join(part, pad)
rib = s3d.at(s3d.box("Radial rib", RIB_WIDTH, SHEET_THICKNESS, RIB_HEIGHT), x=BASE_RADIUS - RIB_WIDTH / 2, z=SHEET_THICKNESS + CENTRAL_PAD_HEIGHT)
s3d.join(part, s3d.at(rib, on=s3d.ring(RIB_COUNT, 0)))
s3d.hole(part, HOLE_DIAMETER)
s3d.soften(part, TOP_FILLET, angle=30)