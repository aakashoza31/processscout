import sand3d as s3d

FLANGE_WIDTH = 80.0
FLANGE_HEIGHT = 60.0
LEG_THICKNESS = 12.0
FLANGE_THICKNESS = 10.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 40.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
FILLET_RADIUS = 4.0
CHAMFER_DIST = 1.0

inner_width = FLANGE_WIDTH - LEG_THICKNESS
inner_height = FLANGE_HEIGHT - LEG_THICKNESS
inner_offset = LEG_THICKNESS / 2
hole_x = -FLANGE_WIDTH / 2 + LEG_THICKNESS / 2
first_hole_y = -FLANGE_HEIGHT / 2 + LEG_THICKNESS / 2 + HOLE_SPACING / 2

flange = s3d.extrude("Flange", s3d.rect(FLANGE_WIDTH, FLANGE_HEIGHT), FLANGE_THICKNESS)
opening = s3d.at(s3d.box("Inner opening", inner_width, inner_height, FLANGE_THICKNESS * 2), x=inner_offset, y=inner_offset, z=-FLANGE_THICKNESS / 2)
s3d.cut(flange, opening)
s3d.hole(flange, HOLE_DIAMETER, on=s3d.grid(1, 3, 0, HOLE_SPACING).move(x=hole_x, y=first_hole_y + HOLE_SPACING))