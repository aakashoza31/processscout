import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 2.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 20.0
RIB_HEIGHT_FACTOR = 0.7
HOLE_DIAMETER = 12.0
CHAMFER_DIST = 1.0

inner_length = OUTER_LENGTH - 2 * WALL_THICKNESS
inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
inner_height = OUTER_HEIGHT - 2 * WALL_THICKNESS
rib_height = inner_height * RIB_HEIGHT_FACTOR

shell = s3d.box("Outer shell", OUTER_LENGTH, OUTER_WIDTH, OUTER_HEIGHT)
cavity = s3d.box("Interior cavity", inner_length, inner_width, inner_height)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(shell, cavity)
s3d.chamfer(shell, CHAMFER_DIST, edges="all", angle=30)
rib = s3d.box("Interior rib", RIB_THICKNESS, RIB_WIDTH, rib_height)
s3d.at(rib, x=-(inner_length / 2) + RIB_THICKNESS / 2, z=(OUTER_HEIGHT-rib_height)/2)
s3d.join(shell, rib)
s3d.hole(shell, HOLE_DIAMETER)