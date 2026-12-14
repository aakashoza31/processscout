import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_CAVITY_RADIUS = 25.0
HEIGHT = 30.0
SHELL_THICKNESS = 4.0
OPENING_WIDTH = 20.0
OPENING_HEIGHT = 12.0
OPENING_FILLET_RADIUS = 0.5
RIB_WIDTH = 6.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 22.0
RIB_SPACING_ANGLE = 30.0

housing = s3d.cylinder("GearHousing", 2 * OUTER_RADIUS, HEIGHT)
interior = s3d.at(s3d.cylinder("ShellInterior", 2 * (OUTER_RADIUS - SHELL_THICKNESS), HEIGHT - 2 * SHELL_THICKNESS), z=SHELL_THICKNESS)
s3d.cut(housing, interior)
s3d.hole(housing, 2 * INNER_CAVITY_RADIUS)
opening = s3d.at(s3d.box("SideOpening", HEIGHT + 2 * SHELL_THICKNESS, OPENING_HEIGHT, OPENING_WIDTH), x=OUTER_RADIUS - (HEIGHT + 2 * SHELL_THICKNESS) / 2, z=HEIGHT / 2)
s3d.cut(housing, opening)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.ring(360 // 30, INNER_CAVITY_RADIUS - RIB_THICKNESS / 2), z=RIB_HEIGHT / 2)
s3d.join(housing, ribs)
s3d.fillet(housing, OPENING_FILLET_RADIUS, edges="all")