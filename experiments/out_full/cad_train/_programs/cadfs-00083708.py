import sand3d as s3d

LENGTH = 105.0
WIDTH = 70.0
BODY_HEIGHT = 25.0
WALL_THICKNESS = 5.0
STUD_DIAMETER = 25.0
STUD_HEIGHT = 7.5
STUD_COLUMNS = 3
STUD_ROWS = 2
STUD_PITCH = 35.0
STUD_MARGIN = 17.5
RIB_THICKNESS = 2.5
RIB_MARGIN = 5.0
RIB_BASE_Z = 5.1
CORNER_RADIUS = 2.0

CAVITY_HEIGHT = BODY_HEIGHT - WALL_THICKNESS
RIB_HEIGHT = CAVITY_HEIGHT - RIB_BASE_Z
RIB_LENGTH = LENGTH - 2 * RIB_MARGIN
RIB_WIDTH = WIDTH - 2 * RIB_MARGIN

body = s3d.extrude("Brick", s3d.rect(LENGTH, WIDTH, r=CORNER_RADIUS), BODY_HEIGHT)
cavity = s3d.box("Underside cavity", LENGTH - 2 * WALL_THICKNESS, WIDTH - 2 * WALL_THICKNESS, CAVITY_HEIGHT + 1.0)
cavity = s3d.at(cavity, z=-0.5)
s3d.cut(body, cavity)

rib_x = s3d.box("Interior rib X", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT)
rib_x = s3d.at(rib_x, z=RIB_BASE_Z)
rib_y = s3d.box("Interior rib Y", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT)
rib_y = s3d.at(rib_y, z=RIB_BASE_Z)
s3d.join(body, rib_x, rib_y)

stud_frames = s3d.grid(STUD_COLUMNS, STUD_ROWS, STUD_PITCH, STUD_PITCH)
studs = s3d.at(s3d.cylinder("Studs", STUD_DIAMETER, STUD_HEIGHT), on=stud_frames, z=BODY_HEIGHT)
s3d.join(body, studs)