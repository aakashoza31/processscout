import sand3d as s3d

OUTER_DIAMETER = 70
INNER_DIAMETER = 30
HEIGHT = 20
RIDGE_WIDTH = 8
RIDGE_HEIGHT = 3
RIB_THICKNESS = 3
RIB_HEIGHT = 2
RIB_SPACING_Z = 4
HOLE_DIAMETER = 8
HOLE_CENTER_RADIUS = (INNER_DIAMETER / 2 + OUTER_DIAMETER / 2) / 2

base = s3d.tube("base", OUTER_DIAMETER, INNER_DIAMETER, HEIGHT)
ridge = s3d.tube("ridge", INNER_DIAMETER + 2 * RIDGE_WIDTH, INNER_DIAMETER, RIDGE_HEIGHT)
ridge = s3d.at(ridge, z=HEIGHT / 2 - RIDGE_HEIGHT / 2)
base = s3d.join(base, ridge)

def add_rib(base, z):
    rib = s3d.tube("rib", OUTER_DIAMETER + 2 * RIB_THICKNESS, OUTER_DIAMETER - RIB_THICKNESS / 5, RIB_HEIGHT)
    return s3d.join(base, s3d.at(rib, z=z))

base = add_rib(base, 0)
base = add_rib(base, RIB_SPACING_Z)
base = add_rib(base, 2 * RIB_SPACING_Z)
base = add_rib(base, 3 * RIB_SPACING_Z)
base = add_rib(base, 4 * RIB_SPACING_Z)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(3, HOLE_CENTER_RADIUS))