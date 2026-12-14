import sand3d as s3d

BASE_WIDTH = 80.0
SECTION_HEIGHT = 60.0
WALL_THICKNESS = 6.0
EXTRUDE_LENGTH = 30.0
FILLET_RADIUS = 3.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0

outer = s3d.extrude("WallMountU", s3d.rect(BASE_WIDTH, SECTION_HEIGHT, r=FILLET_RADIUS), EXTRUDE_LENGTH)
inner_width = BASE_WIDTH - 2 * WALL_THICKNESS
inner_bottom = -SECTION_HEIGHT / 2 + WALL_THICKNESS
inner_top = SECTION_HEIGHT / 2 + WALL_THICKNESS
inner_height = inner_top - inner_bottom
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(inner_width, inner_height, r=FILLET_RADIUS), EXTRUDE_LENGTH), y=(inner_bottom + inner_top) / 2)
s3d.cut(outer, cavity)
s3d.hole(outer, HOLE_DIAMETER, on=[s3d.Frame((0, -HOLE_SPACING / 2, EXTRUDE_LENGTH / 2), normal=(1, 0, 0)), s3d.Frame((0, HOLE_SPACING / 2, EXTRUDE_LENGTH / 2), normal=(1, 0, 0))])