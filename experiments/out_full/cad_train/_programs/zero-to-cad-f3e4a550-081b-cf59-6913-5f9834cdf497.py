import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 2.0
GROOVE_OUTER_DIA = 30.0
GROOVE_INNER_DIA = 20.0
GROOVE_DEPTH = 1.5
HOLE_DIA = 4.0
HOLE_OFFSET = 10.0
CHAMFER_DIST = 0.5

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * HOLE_OFFSET, PLATE_WIDTH - 2 * HOLE_OFFSET))
outer = s3d.cylinder("groove_outer", GROOVE_OUTER_DIA, GROOVE_DEPTH)
inner = s3d.cylinder("groove_inner", GROOVE_INNER_DIA, GROOVE_DEPTH)
ring_tool = s3d.cut(outer, inner)
s3d.at(ring_tool, z=0)
s3d.cut(plate, s3d.at(ring_tool, z=0))
s3d.chamfer(plate, CHAMFER_DIST, edges="top")