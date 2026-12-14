import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
CORNER_CHAMFER = 0.8
SCREW_CLEARANCE_DIAMETER = 4.0
COUNTERBORE_DIAMETER = 8.0
COUNTERBORE_DEPTH = 4.0
FIN_HEIGHT = 15.0
FIN_THICKNESS = 2.0
FIN_GAP = 3.0
NUM_RINGS = 4
INITIAL_RING_OUTER_RADIUS = 12.0
TOP_CHAMFER = 0.5

def ring_fin(outer_radius):
    inner_radius = outer_radius - FIN_THICKNESS
    fin = s3d.revolve("annular fin", [
        (inner_radius, 0),
        (outer_radius, 0),
        (outer_radius, FIN_HEIGHT - TOP_CHAMFER),
        (outer_radius - TOP_CHAMFER, FIN_HEIGHT),
        (inner_radius + TOP_CHAMFER, FIN_HEIGHT),
        (inner_radius, FIN_HEIGHT - TOP_CHAMFER),
    ])
    return s3d.at(fin, z=BASE_THICKNESS)

base = s3d.extrude("base plate", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CORNER_CHAMFER), BASE_THICKNESS)
s3d.hole(base, SCREW_CLEARANCE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
for_fin_0 = ring_fin(INITIAL_RING_OUTER_RADIUS)
for_fin_1 = ring_fin(INITIAL_RING_OUTER_RADIUS + FIN_THICKNESS + FIN_GAP)
for_fin_2 = ring_fin(INITIAL_RING_OUTER_RADIUS + 2 * (FIN_THICKNESS + FIN_GAP))
for_fin_3 = ring_fin(INITIAL_RING_OUTER_RADIUS + 3 * (FIN_THICKNESS + FIN_GAP))
s3d.join(base, for_fin_0, for_fin_1, for_fin_2, for_fin_3)