import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
CAP_THICKNESS = 12.0
RIB_HEIGHT = 4.0
RIB_RADIAL_WIDTH = 6.0
CHAMFER_DIST = 0.8
RIB_COUNT = 4
RIB_WIDTH = 6.0
RIB_DEPTH = 3.0

base = s3d.cylinder("cap", OUTER_DIAMETER, CAP_THICKNESS)
s3d.hole(base, INNER_DIAMETER)
ring_outer = s3d.cylinder("raised ring", OUTER_DIAMETER, RIB_HEIGHT)
ring_inner = s3d.cylinder("ring cutter", OUTER_DIAMETER - 2 * RIB_RADIAL_WIDTH, RIB_HEIGHT)
ring = s3d.cut(ring_outer, ring_inner)
ring = s3d.at(ring, z=CAP_THICKNESS)
s3d.join(base, ring)
blocks = s3d.at(s3d.box("radial rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, INNER_DIAMETER / 2 + 5.0), z=CAP_THICKNESS)
s3d.join(base, blocks)
s3d.chamfer(base, CHAMFER_DIST, angle=30)
