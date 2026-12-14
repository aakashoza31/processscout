import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
RIM_HEIGHT = 10.0
RIM_OUTER_DIAMETER = 50.0
RIM_WALL_THICKNESS = 3.0
RIM_INNER_DIAMETER = RIM_OUTER_DIAMETER - 2 * RIM_WALL_THICKNESS
HOLE_CLEARANCE_DIA = 5.5
HOLE_SPACING = 25.0
NUM_HOLES = 5
CHAMFER_SIZE = 0.8
FILLET_EDGE_SIZE = 1.2
RIB_WIDTH = 10.0
RIB_DEPTH = 2.0
CORNER_SEGMENTS = 8
GROOVE_LENGTH = BASE_LENGTH - 2 * RIM_WALL_THICKNESS

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=FILLET_EDGE_SIZE), BASE_THICKNESS)
s3d.pocket(base, s3d.rect(GROOVE_LENGTH, RIB_WIDTH), depth=RIB_DEPTH, on=base.face("top"))
outer = s3d.extrude("OuterRim", s3d.polygon(6, RIM_OUTER_DIAMETER), RIM_HEIGHT)
outer = s3d.at(outer, z=BASE_THICKNESS)
inner = s3d.extrude("InnerCutter", s3d.polygon(6, RIM_INNER_DIAMETER), RIM_HEIGHT + 0.02)
inner = s3d.at(inner, z=BASE_THICKNESS)
s3d.join(base, outer)
s3d.cut(base, inner)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
s3d.hole(base, HOLE_CLEARANCE_DIA, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING))