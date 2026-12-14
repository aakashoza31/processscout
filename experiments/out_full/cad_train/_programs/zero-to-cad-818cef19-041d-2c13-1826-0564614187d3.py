import sand3d as s3d

COVER_LENGTH = 80
COVER_WIDTH = 50
COVER_THICKNESS = 6
SHELL_THICKNESS = 1.5
OUTER_FILLET_RADIUS = 2
VENT_HOLE_DIAMETER = 2
VENT_SPACING = 6
VENT_ROWS = 5
VENT_COLUMNS = 7
RIB_WIDTH_FACTOR = 0.8
RIB_HEIGHT_FACTOR = 0.2

inner_length = COVER_LENGTH - 2 * SHELL_THICKNESS
inner_width = COVER_WIDTH - 2 * SHELL_THICKNESS
outer_hole_diameter = COVER_LENGTH * 0.4
inner_hole_diameter = outer_hole_diameter + 2 * SHELL_THICKNESS
rib_width = COVER_LENGTH * RIB_WIDTH_FACTOR
rib_height = COVER_WIDTH * RIB_HEIGHT_FACTOR
rib_depth = SHELL_THICKNESS / 2

plate = s3d.at(s3d.box("cover", COVER_LENGTH, COVER_WIDTH, COVER_THICKNESS), z=rib_depth)
s3d.hole(plate, outer_hole_diameter)
cavity = s3d.at(s3d.box("cavity", inner_length, inner_width, COVER_THICKNESS - 2 * SHELL_THICKNESS), z=rib_depth + SHELL_THICKNESS)
s3d.hole(cavity, inner_hole_diameter)
s3d.cut(plate, cavity)
s3d.fillet(plate, OUTER_FILLET_RADIUS, edges="top")
s3d.hole(plate, VENT_HOLE_DIAMETER, depth=SHELL_THICKNESS * 2, on=s3d.grid(VENT_COLUMNS, VENT_ROWS, VENT_SPACING, VENT_SPACING).move(z=rib_depth + COVER_THICKNESS))
rib = s3d.at(s3d.box("underside rib", rib_width, rib_height, rib_depth), z=0)
s3d.join(plate, rib)