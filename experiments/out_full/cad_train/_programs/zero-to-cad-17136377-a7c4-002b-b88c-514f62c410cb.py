import sand3d as s3d

CYL_DIAMETER = 80.0
CYL_LENGTH = 100.0
WALL_THICKNESS = 4.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 8.0
RIB_SPACING = 20.0
NOTCH_WIDTH = 30.0
NOTCH_DEPTH = 12.0
NOTCH_POSITION = 40.0
FILLET_RADIUS = 5.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 15.0
OVERLAP = 0.5

outer_radius = CYL_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
inner_length = CYL_LENGTH - 2 * WALL_THICKNESS

conduit = s3d.cylinder("Conduit", CYL_DIAMETER, CYL_LENGTH)
interior = s3d.at(s3d.cylinder("Interior", inner_radius * 2, inner_length), z=WALL_THICKNESS)
conduit = s3d.cut(conduit, interior)
s3d.fillet(conduit, FILLET_RADIUS, edges="top")

def rib(z):
    return s3d.at(s3d.box("Rib", RIB_HEIGHT, WALL_THICKNESS, RIB_WIDTH), x=outer_radius + RIB_HEIGHT / 2 - OVERLAP, z=z)

conduit = s3d.join(conduit, rib(WALL_THICKNESS + RIB_WIDTH / 2))
conduit = s3d.join(conduit, rib(WALL_THICKNESS + RIB_WIDTH / 2 + RIB_SPACING))
conduit = s3d.join(conduit, rib(WALL_THICKNESS + RIB_WIDTH / 2 + 2 * RIB_SPACING))
conduit = s3d.join(conduit, rib(WALL_THICKNESS + RIB_WIDTH / 2 + 3 * RIB_SPACING))
s3d.hole(conduit, HOLE_DIAMETER, on=[(HOLE_OFFSET, HOLE_OFFSET), (-HOLE_OFFSET, HOLE_OFFSET), (-HOLE_OFFSET, -HOLE_OFFSET), (HOLE_OFFSET, -HOLE_OFFSET)])
conduit = s3d.transform(conduit, x=-RIB_HEIGHT / 2 + OVERLAP / 2)