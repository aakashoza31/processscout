import sand3d as s3d

MAJOR_DIA = 80.0
MINOR_DIA = 30.0
LENGTH = 80.0
WALL = 1.0
HOLE_DIA = 3.2
HOLE_CNT = 6
STIFFENER_THICK = 2.0
STIFFENER_WIDTH = MINOR_DIA
FILLET_RADIUS = 0.3

outer = s3d.extrude("outer_shell", s3d.ellipse(MAJOR_DIA, MINOR_DIA), LENGTH)
inner = s3d.at(s3d.extrude("inner_void", s3d.ellipse(MAJOR_DIA - 2 * WALL, MINOR_DIA - 2 * WALL), LENGTH - 2 * WALL), z=WALL)
s3d.cut(outer, inner)
stiffener = s3d.at(s3d.box("stiffener", STIFFENER_THICK, STIFFENER_WIDTH, LENGTH), x=MAJOR_DIA / 2 - WALL / 2)
s3d.join(outer, stiffener)
pocket_width = STIFFENER_WIDTH / 2
pocket_length = LENGTH / 2
pocket_depth = STIFFENER_THICK + WALL
pocket = s3d.at(s3d.box("pocket_cutter", pocket_depth, pocket_width, pocket_length), x=-MAJOR_DIA / 2 + WALL / 2, z=LENGTH / 2)
s3d.cut(outer, pocket)