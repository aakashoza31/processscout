import sand3d as s3d

OUTER_WIDTH = 80
OUTER_HEIGHT = 50
THICKNESS = 10
WALL_CLEARANCE = 5
RIB_WIDTH = 8
RIB_LENGTH = 30
RIB_HEIGHT = 5
RIB_SPACING = 20
EDGE_CHAMFER = 0.5
CYLINDER_DIA = 30
CYLINDER_DEPTH = 8
BOLT_DIA = 4.5
CBORE_DIA = 8.6
CBORE_DEPTH = 3

inner_w = OUTER_WIDTH - 2 * WALL_CLEARANCE
inner_h = OUTER_HEIGHT - 2 * WALL_CLEARANCE
outer = s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, chamfer=EDGE_CHAMFER)
inner = s3d.rect(inner_w, inner_h, chamfer=EDGE_CHAMFER)
base = s3d.extrude("wall_mount_ring", outer, THICKNESS)
opening = s3d.extrude("opening", inner, THICKNESS)
s3d.cut(base, opening)

def rib(x, y):
    return s3d.at(s3d.extrude("mounting_rib", s3d.rect(RIB_WIDTH, RIB_LENGTH, chamfer=EDGE_CHAMFER), RIB_HEIGHT), x=x, y=y)

ribs = [rib(RIB_SPACING, RIB_SPACING), rib(-RIB_SPACING, RIB_SPACING), rib(RIB_SPACING, -RIB_SPACING), rib(-RIB_SPACING, -RIB_SPACING)]
s3d.join(base, ribs)