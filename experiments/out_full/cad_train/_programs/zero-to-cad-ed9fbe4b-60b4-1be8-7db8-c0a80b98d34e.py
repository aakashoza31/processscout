import sand3d as s3d

LENGTH = 80
WIDTH = 40
THICKNESS = 12
WALL_THICKNESS = 2
HOLE_DIAMETER = 6
EDGE_MARGIN = 10
RIB_WIDTH = 6
RIB_HEIGHT = 4
RIB_SPACING = 10
CHAMFER_DIST = 1

outer = s3d.box("Outer shell", LENGTH, WIDTH, THICKNESS)
s3d.at(outer, z=THICKNESS / 4)
cavity = s3d.box("Enclosed cavity", LENGTH - 2 * WALL_THICKNESS, WIDTH - 2 * WALL_THICKNESS, THICKNESS - 2 * WALL_THICKNESS)
s3d.at(cavity, z=THICKNESS / 4 + WALL_THICKNESS)
s3d.cut(outer, cavity)
s3d.chamfer(outer, CHAMFER_DIST, edges="all", angle=45)
s3d.hole(outer, HOLE_DIAMETER, on=s3d.grid(2, 2, LENGTH - 2 * EDGE_MARGIN, WIDTH - 2 * EDGE_MARGIN))
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, THICKNESS / 2), on=s3d.grid(6, 1, RIB_SPACING).move(x=-RIB_SPACING / 2), z=0)
s3d.join(outer, ribs)