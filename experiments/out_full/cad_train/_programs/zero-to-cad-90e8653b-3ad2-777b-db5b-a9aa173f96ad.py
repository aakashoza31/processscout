import sand3d as s3d

BLOCK_SIZE = 80.0
LEG_WIDTH = 25.0
WALL_THICKNESS = 3.0
CORNER_FILLET = 5.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 12.0
RIB_SPACING = 20.0
TAP_HOLE_DIA = 5.0

outer = s3d.extrude("outer", s3d.rect(LEG_WIDTH, BLOCK_SIZE), BLOCK_SIZE)
arm = s3d.extrude("arm", s3d.rect(BLOCK_SIZE, LEG_WIDTH), BLOCK_SIZE)
s3d.join(outer, arm)
s3d.soften(outer, CORNER_FILLET, angle=30)

cavity_width = LEG_WIDTH - 2 * WALL_THICKNESS
cavity_length = BLOCK_SIZE - 2 * WALL_THICKNESS
cavity_height = BLOCK_SIZE - 2 * WALL_THICKNESS
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(cavity_width, cavity_length), cavity_height), z=WALL_THICKNESS)
cavity_arm = s3d.at(s3d.extrude("cavity_arm", s3d.rect(cavity_length, cavity_width), cavity_height), z=WALL_THICKNESS)
s3d.join(cavity, cavity_arm)
s3d.soften(cavity, CORNER_FILLET - WALL_THICKNESS, angle=30)
s3d.cut(outer, cavity)

inner_wall_x = LEG_WIDTH - WALL_THICKNESS - RIB_THICKNESS / 2
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_THICKNESS, RIB_HEIGHT), BLOCK_SIZE), x=inner_wall_x, y=WALL_THICKNESS + RIB_HEIGHT / 2)
s3d.join(outer, rib)
s3d.hole(outer, TAP_HOLE_DIA)