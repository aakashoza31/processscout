import sand3d as s3d

BLOCK_LENGTH = 60.0
BLOCK_WIDTH = 60.0
BLOCK_THICKNESS = 15.0
CENTRAL_HOLE_DIAMETER = 12.0
CENTRAL_HOLE_DEPTH = 10.0
RIB_OUTER_DIA = 30.0
RIB_HEIGHT = 5.0
CLEARANCE_HOLE_DIAMETER = 5.0
CLEARANCE_OFFSET = 20.0
CHAMFER_SIZE = 0.8
FILLET_RADIUS = 2.0

base = s3d.extrude("Part", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=FILLET_RADIUS), BLOCK_THICKNESS)
rib_side_height = RIB_HEIGHT - CHAMFER_SIZE
rib_side = s3d.at(s3d.cylinder("rib side", RIB_OUTER_DIA, rib_side_height), z=BLOCK_THICKNESS)
rib_side = s3d.at(rib_side, z=BLOCK_THICKNESS)
rib_chamfer = s3d.at(s3d.cone("rib chamfer", RIB_OUTER_DIA, CHAMFER_SIZE, d2=RIB_OUTER_DIA - 2 * CHAMFER_SIZE), z=BLOCK_THICKNESS + rib_side_height)
s3d.join(base, rib_side, rib_chamfer)

hole_straight_depth = CENTRAL_HOLE_DEPTH - CHAMFER_SIZE
central_cutter = s3d.at(s3d.cylinder("central hole cutter", CENTRAL_HOLE_DIAMETER, hole_straight_depth), z=BLOCK_THICKNESS + RIB_HEIGHT - CENTRAL_HOLE_DEPTH)
s3d.cut(base, central_cutter)
hole_chamfer = s3d.at(s3d.cone("central hole chamfer", CENTRAL_HOLE_DIAMETER + 2 * CHAMFER_SIZE, CHAMFER_SIZE, d2=CENTRAL_HOLE_DIAMETER), z=BLOCK_THICKNESS + RIB_HEIGHT - CHAMFER_SIZE)
s3d.cut(base, hole_chamfer)
s3d.hole(base, CLEARANCE_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * CLEARANCE_OFFSET, 2 * CLEARANCE_OFFSET))