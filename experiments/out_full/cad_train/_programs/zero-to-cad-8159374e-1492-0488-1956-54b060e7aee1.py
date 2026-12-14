import sand3d as s3d

OUTER_DIAMETER = 70
KNOB_HEIGHT = 20
WALL_THICKNESS = 4
FLAT_WIDTH = 30
FLAT_HEIGHT = 12
CHAMFER_DISTANCE = 1.5
COUNTERBORE_DIAMETER = 8
SET_SCREW_DIAMETER = 4
SET_SCREW_DEPTH = 5

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
flat_center_x = outer_radius - FLAT_WIDTH / 2

body = s3d.cylinder("body", OUTER_DIAMETER, KNOB_HEIGHT)
flat_extension = s3d.at(s3d.box("flat_extension", FLAT_WIDTH, FLAT_HEIGHT, KNOB_HEIGHT), x=flat_center_x)
s3d.join(body, flat_extension)
s3d.cut(body, s3d.cylinder("inner_cylinder", inner_radius * 2, KNOB_HEIGHT + 2 * WALL_THICKNESS))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="bottom")