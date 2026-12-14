import sand3d as s3d

CAP_DIAMETER = 80.0
CAP_HEIGHT = 25.0
WALL_THICKNESS = 5.0
BORE_DIAMETER = 30.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
RIB_SPACING = 5.0
RIB_START = 2.0
EXT_RIB_THICKNESS = 2.0
EXT_RIB_HEIGHT = 3.0
EXT_RIB_SPACING = 4.0
EXT_RIB_START = 1.5
FLANGE_EXTENSION = 10.0
FLANGE_HEIGHT = 5.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 6.0
HOLE_CIRCLE_OFFSET = 20.0
NUM_HOLES = 4

outer_radius = CAP_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS

body = s3d.extrude("cap", s3d.circle(CAP_DIAMETER), CAP_HEIGHT)
s3d.hole(body, BORE_DIAMETER)
flange = s3d.at(s3d.extrude("flange", s3d.circle(CAP_DIAMETER + 2 * FLANGE_EXTENSION), FLANGE_HEIGHT), z=-FLANGE_HEIGHT)
s3d.hole(flange, CAP_DIAMETER)
s3d.join(body, flange)

def inner_rib(z):
    rib = s3d.extrude("inner rib", s3d.circle(BORE_DIAMETER + 2 * RIB_THICKNESS), RIB_HEIGHT)
    s3d.hole(rib, BORE_DIAMETER)
    s3d.at(rib, z=z)
    s3d.join(body, rib)

inner_rib(RIB_START)
inner_rib(RIB_START + RIB_SPACING)
inner_rib(RIB_START + 2 * RIB_SPACING)
inner_rib(RIB_START + 3 * RIB_SPACING)
inner_rib(RIB_START + 4 * RIB_SPACING)


def outer_rib(z):
    rib = s3d.extrude("outer rib", s3d.circle(CAP_DIAMETER + 2 * EXT_RIB_THICKNESS), EXT_RIB_HEIGHT)
    s3d.hole(rib, CAP_DIAMETER)
    s3d.at(rib, z=z)
    s3d.join(body, rib)

outer_rib(EXT_RIB_START)
outer_rib(EXT_RIB_START + EXT_RIB_SPACING)
outer_rib(EXT_RIB_START + 2 * EXT_RIB_SPACING)
outer_rib(EXT_RIB_START + 3 * EXT_RIB_SPACING)
outer_rib(EXT_RIB_START + 4 * EXT_RIB_SPACING)
outer_rib(EXT_RIB_START + 5 * EXT_RIB_SPACING)

s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(NUM_HOLES, inner_radius - HOLE_CIRCLE_OFFSET), depth=CAP_HEIGHT + FLANGE_HEIGHT + CAP_HEIGHT + FLANGE_HEIGHT)
s3d.chamfer(body, CHAMFER_SIZE, edges="bottom")