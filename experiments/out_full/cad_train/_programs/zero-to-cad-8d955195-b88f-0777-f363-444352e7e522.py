import sand3d as s3d

OUTER_DIAMETER = 30
WALL_THICKNESS = 2
BELLOWS_LENGTH = 80
RIB_HEIGHT = 1
RIB_WIDTH = 4
RIB_SPACING = 10
VENT_HOLE_DIAMETER = 4
VENT_ROWS = 4
VENT_COLS = 6
VENT_SPACING_X = 8
VENT_SPACING_Y = 8
FILLET_RADIUS = 1

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
body = s3d.cylinder("Bellows", OUTER_DIAMETER, BELLOWS_LENGTH)
cavity = s3d.at(s3d.cylinder("cavity", inner_radius * 2, BELLOWS_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
fin = s3d.at(s3d.box("rib", RIB_HEIGHT, RIB_WIDTH, BELLOWS_LENGTH), x=inner_radius + RIB_HEIGHT / 2, z=-BELLOWS_LENGTH / 2)
s3d.join(body, fin)
s3d.fillet(body, FILLET_RADIUS, edges="top")
s3d.hole(body, VENT_HOLE_DIAMETER, on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING_X, VENT_SPACING_Y).move(z=BELLOWS_LENGTH / 2))
s3d.transform(body, z=BELLOWS_LENGTH / 2)
