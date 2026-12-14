import sand3d as s3d

OUTER_RADIUS = 35.0
WALL_THICKNESS = 4.0
CAP_HEIGHT = 25.0
FLANGE_RADIUS = 45.0
FLANGE_THICKNESS = 5.0
RIB_WIDTH = 5.0
RIB_DEPTH = 6.0
RIB_COUNT = 8
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 4.0
HOLE_PATTERN_COUNT = 4
HOLE_OFFSET_RADIUS = FLANGE_RADIUS - 10.0

inner_radius = OUTER_RADIUS - WALL_THICKNESS
z_mid = CAP_HEIGHT / 2.0
rib_center = inner_radius - RIB_DEPTH / 2.0

cap = s3d.cylinder("cap", OUTER_RADIUS * 2, CAP_HEIGHT)
interior = s3d.cylinder("interior", inner_radius * 2, CAP_HEIGHT)
s3d.cut(cap, interior)
flange = s3d.at(s3d.cylinder("flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS), z=CAP_HEIGHT)
s3d.join(cap, flange)
s3d.chamfer(cap, CHAMFER_DIST, edges="top", angle=30)
s3d.hole(cap, HOLE_DIAMETER, on=s3d.ring(HOLE_PATTERN_COUNT, HOLE_OFFSET_RADIUS))

rib_profile = s3d.rect(RIB_WIDTH, RIB_DEPTH)
rib_path = s3d.spline([(rib_center, 0, 0), (rib_center * 2, 0, z_mid), (rib_center * 3, 0, CAP_HEIGHT)], tangents=((rib_center, 0, z_mid), (rib_center, 0, z_mid)))
rib = s3d.sweep("rib", rib_profile, rib_path)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, 0))
s3d.join(cap, ribs)
s3d.split(cap, s3d.Frame((0, 0, 0)), keep="above")