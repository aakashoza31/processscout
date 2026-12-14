import sand3d as s3d

KNOB_OUTER_RADIUS = 30.0
KNOB_HEIGHT = 40.0
WALL_THICKNESS = 4.0
SHAFT_RADIUS = 8.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 4.0
RIB_LENGTH = WALL_THICKNESS
RIB_ANGLE_SPACING = 15.0
CHAMFER_SIZE = 1.0

body = s3d.cylinder("Knob", 2 * KNOB_OUTER_RADIUS, KNOB_HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", 2 * (KNOB_OUTER_RADIUS - WALL_THICKNESS), KNOB_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, 2 * SHAFT_RADIUS)
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_LENGTH)
ribs = s3d.at(rib, on=s3d.ring(24, KNOB_OUTER_RADIUS - WALL_THICKNESS / 2).move(z=KNOB_HEIGHT / 2 - RIB_HEIGHT / 2))
s3d.join(body, ribs)
s3d.chamfer(body, CHAMFER_SIZE, edges="top")