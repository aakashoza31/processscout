import sand3d as s3d
OUTER_DIAMETER = 60
CAP_HEIGHT = 20
WALL_THICKNESS = 3
VENT_SLOT_WIDTH = 20
VENT_SLOT_HEIGHT = 8
RIB_WIDTH = 4
RIB_SPACING = 10
RIB_NX = 5
RIB_NY = 5
RIB_HEIGHT = 2
CHAMFER_SIZE = 1

body = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, CAP_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
vent = s3d.at(s3d.box("Vent cutter", VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT, WALL_THICKNESS), z=CAP_HEIGHT - WALL_THICKNESS - WALL_THICKNESS / 2)
s3d.cut(body, vent)
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_WIDTH), RIB_HEIGHT), on=s3d.grid(RIB_NX, RIB_NY, RIB_SPACING, RIB_SPACING), z=-RIB_HEIGHT)
s3d.join(body, ribs)
s3d.chamfer(body, CHAMFER_SIZE, angle=45)