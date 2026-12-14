import sand3d as s3d

OUTER_RADIUS = 45.0
HUB_RADIUS = 10.0
DISK_THICKNESS = 10.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 8.0
RIB_COUNT = 12
HOLE_DIA = 6.0
HOLE_COUNT = 8
HOLE_RADIUS = 25.0
CHAMFER_DIST = 1.0
OVERLAP = 2.0

RIB_CENTER_RADIUS = OUTER_RADIUS + RIB_HEIGHT / 2.0 - OVERLAP

base = s3d.cylinder("annular_base", 2 * OUTER_RADIUS, DISK_THICKNESS)
s3d.hole(base, 2 * HUB_RADIUS)
ribs = s3d.at(s3d.box("radial_rib", RIB_HEIGHT, RIB_WIDTH, DISK_THICKNESS), on=s3d.ring(RIB_COUNT, RIB_CENTER_RADIUS))
s3d.join(base, ribs)
s3d.hole(base, HOLE_DIA, on=s3d.ring(HOLE_COUNT, HOLE_RADIUS))
s3d.chamfer(base, CHAMFER_DIST, edges="top")