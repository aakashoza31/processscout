import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
CLEARANCE_HOLE_DIAMETER = 12.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 2.0
EDGE_CHAMFER = 0.5
CORNER_HOLE_DIAMETER = 4.0
CORNER_HOLE_OFFSET = 25.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 30.0
SLOT_OFFSET = 36.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 2.0
RIB_LENGTH = 20.0
RIB_OFFSET = 15.0

plate = s3d.at(s3d.extrude("Base", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS), z=RIB_HEIGHT)
s3d.chamfer(plate, EDGE_CHAMFER)
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER)
s3d.hole(plate, CORNER_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * CORNER_HOLE_OFFSET, 2 * CORNER_HOLE_OFFSET))
s3d.pocket(plate, s3d.circle(OUTER_DIAMETER - GROOVE_WIDTH), depth=GROOVE_DEPTH)
slot = s3d.at(s3d.box("Access slot", SLOT_LENGTH, SLOT_WIDTH, PLATE_THICKNESS + RIB_HEIGHT + 2), x=SLOT_OFFSET, z=RIB_HEIGHT - 1)
s3d.cut(plate, slot)

def rib(angle):
    return s3d.at(s3d.extrude("Underside rib", s3d.rect(RIB_LENGTH, RIB_WIDTH), RIB_HEIGHT), x=RIB_OFFSET, rz=angle)

s3d.join(plate, rib(0), rib(90), rib(180), rib(270))