import sand3d as s3d

COVER_DIAMETER = 80.0
WALL_THICKNESS = 4.0
COVER_HEIGHT = 15.0
FILLET_RADIUS = 2.0
VENT_HOLE_DIAMETER = 3.0
VENT_SPACING = 6.0
VENT_ROWS = 4
VENT_COLS = 5
RIB_HEIGHT = 2.0
RIB_WIDTH = 30.0
RIB_LENGTH = 5.0

cover = s3d.cylinder("Cover", COVER_DIAMETER, COVER_HEIGHT)
s3d.fillet(cover, FILLET_RADIUS, edges="top bottom")
cavity = s3d.cylinder("Interior cavity", COVER_DIAMETER - 2 * WALL_THICKNESS, COVER_HEIGHT - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(cover, cavity)
s3d.hole(cover, VENT_HOLE_DIAMETER, on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING, VENT_SPACING))
rib = s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT)
rib_a = s3d.at(s3d.copy(rib), x=RIB_LENGTH / 2, y=COVER_DIAMETER / 2, z=COVER_HEIGHT / 2 - RIB_HEIGHT / 2)
rib_b = s3d.at(rib, x=-RIB_LENGTH / 2, y=-COVER_DIAMETER / 2, z=COVER_HEIGHT / 2 - RIB_HEIGHT / 2)
s3d.join(cover, rib_a, rib_b)