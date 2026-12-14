import sand3d as s3d

OUTER_DIAMETER = 80.0
RING_THICKNESS = 5.0
CLIP_THICKNESS = 8.0
SPLIT_GAP_WIDTH = 2.0
SPLIT_FILLET_RADIUS = 0.5
CLEARANCE_HOLE_DIAMETER = 20.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_COUNT = 3
RIB_OFFSET_RADIAL = RING_THICKNESS / 2

inner_diameter = OUTER_DIAMETER - 2 * RING_THICKNESS
rib_radius = inner_diameter / 2 + RIB_OFFSET_RADIAL
base = s3d.tube("split ring", OUTER_DIAMETER, inner_diameter, CLIP_THICKNESS)
splitter = s3d.at(s3d.box("split cutter", SPLIT_GAP_WIDTH, OUTER_DIAMETER, CLIP_THICKNESS + RING_THICKNESS), z=-RING_THICKNESS / 2)
s3d.cut(base, splitter)
rib = s3d.box("radial rib", RIB_WIDTH, RIB_HEIGHT, CLIP_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_radius))
s3d.join(base, ribs)
s3d.chamfer(base, 0.5, edges="all", angle=45)
