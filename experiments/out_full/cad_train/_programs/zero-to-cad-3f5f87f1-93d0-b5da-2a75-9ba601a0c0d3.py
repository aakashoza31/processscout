import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 2.0
VIA_HOLE_DIAMETER = 5.0
VIA_HOLE_DEPTH = 4.5
CHAMFER_SIZE = 0.4
GAP_WIDTH = 2.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_COUNT = 8
RIB_RADIUS = 30.0

plate = s3d.cylinder("BasePlate", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.hole(plate, VIA_HOLE_DIAMETER, depth=VIA_HOLE_DEPTH)
outer_tool = s3d.cylinder("GrooveOuter", OUTER_DIAMETER + 2 * CHAMFER_SIZE, GROOVE_DEPTH + CHAMFER_SIZE)
inner_keep = s3d.cylinder("GrooveInner", OUTER_DIAMETER - 2 * GROOVE_WIDTH, GROOVE_DEPTH + 2 * CHAMFER_SIZE)
ring_tool = s3d.cut(outer_tool, inner_keep)
ring_tool = s3d.at(ring_tool, z=0)
plate = s3d.cut(plate, ring_tool)
splitter = s3d.box("RingGap", GAP_WIDTH, PLATE_THICKNESS, GROOVE_DEPTH + CHAMFER_SIZE)
splitter = s3d.at(splitter, x=OUTER_DIAMETER / 2 - GROOVE_WIDTH / 2, z=PLATE_THICKNESS - GROOVE_DEPTH / 2)
plate = s3d.cut(plate, splitter)
rib = s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT)
ribs = s3d.at(rib, z=0.5, on=s3d.ring(RIB_COUNT, RIB_RADIUS))
plate = s3d.join(plate, ribs)
plate = s3d.chamfer(plate, CHAMFER_SIZE, angle=15)
