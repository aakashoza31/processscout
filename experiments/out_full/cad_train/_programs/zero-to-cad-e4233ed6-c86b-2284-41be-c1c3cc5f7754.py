import sand3d as s3d

OUTER_SIZE = 80.0
CROSS_BAR_WIDTH = 30.0
BRACE_THICKNESS = 12.0
WALL_THICKNESS = 2.0
CORNER_FILLET = 1.0
CENTRAL_HOLE_DIA = 30.0
RIB_LENGTH = 15.0
RIB_WIDTH = CROSS_BAR_WIDTH
RIB_THICKNESS = BRACE_THICKNESS

cavity_width = CROSS_BAR_WIDTH - 2 * WALL_THICKNESS
cavity_length = OUTER_SIZE - 2 * WALL_THICKNESS
cavity_height = BRACE_THICKNESS - 2 * WALL_THICKNESS
rib_center = OUTER_SIZE / 2 + RIB_LENGTH / 2

base = s3d.extrude("base", s3d.rect(CROSS_BAR_WIDTH, OUTER_SIZE), BRACE_THICKNESS)
s3d.join(base, s3d.extrude("horizontal bar", s3d.rect(OUTER_SIZE, CROSS_BAR_WIDTH), BRACE_THICKNESS))
s3d.fillet(base, CORNER_FILLET, edges="side")
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(cavity_width, cavity_length), cavity_height), z=WALL_THICKNESS)
horizontal_cavity = s3d.at(s3d.extrude("horizontal cavity", s3d.rect(cavity_length, cavity_width), cavity_height), z=WALL_THICKNESS)
s3d.join(cavity, horizontal_cavity)
s3d.cut(base, cavity)
s3d.hole(base, CENTRAL_HOLE_DIA)

def rib(x, y, w, d):
    return s3d.at(s3d.extrude("rib", s3d.rect(w, d), RIB_THICKNESS), x=x, y=y)

s3d.join(base, rib(rib_center, 0, RIB_LENGTH, RIB_WIDTH), rib(-rib_center, 0, RIB_LENGTH, RIB_WIDTH), rib(0, rib_center, RIB_WIDTH, RIB_LENGTH), rib(0, -rib_center, RIB_WIDTH, RIB_LENGTH))