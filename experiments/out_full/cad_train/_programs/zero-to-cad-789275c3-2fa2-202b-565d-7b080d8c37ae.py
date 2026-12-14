import sand3d as s3d
OVERALL_SIZE = 60
WALL_THICKNESS = 5
LENGTH = 100
CORNER_FILLET_RADIUS = 4
TOP_CHAMFER = 1
HOLE_DIAMETER = 6
HOLE_SPACING = 30
HOLE_EDGE_OFFSET = 10

inner_size = OVERALL_SIZE - 2 * WALL_THICKNESS
inner_height = LENGTH - 2 * WALL_THICKNESS
outer = s3d.extrude("Hollow rounded enclosure", s3d.rect(OVERALL_SIZE, OVERALL_SIZE, r=CORNER_FILLET_RADIUS), LENGTH)
s3d.chamfer(outer, TOP_CHAMFER, edges="top", angle=30)
inner = s3d.at(s3d.extrude("Interior cavity cutter", s3d.rect(inner_size, inner_size, r=WALL_THICKNESS), inner_height), z=WALL_THICKNESS)
s3d.cut(outer, inner)
s3d.hole(outer, HOLE_DIAMETER, depth=OVERALL_SIZE + 2 * WALL_THICKNESS, on=[s3d.Frame((0, -HOLE_EDGE_OFFSET, LENGTH / 2 - HOLE_SPACING / 2), normal=(1, 0, 0)), s3d.Frame((0, -HOLE_EDGE_OFFSET, LENGTH / 2 + HOLE_SPACING / 2), normal=(1, 0, 0)), s3d.Frame((0, HOLE_EDGE_OFFSET, LENGTH / 2 - HOLE_SPACING / 2), normal=(1, 0, 0)), s3d.Frame((0, HOLE_EDGE_OFFSET, LENGTH / 2 + HOLE_SPACING / 2), normal=(1, 0, 0))])