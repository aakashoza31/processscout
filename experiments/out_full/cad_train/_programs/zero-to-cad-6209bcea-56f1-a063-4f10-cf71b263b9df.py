import sand3d as s3d

OUTER_RADIUS = 30
KNOB_LENGTH = 30
WALL_THICKNESS = 2
CABLE_GUIDE_WIDTH = 10
CABLE_GUIDE_DEPTH = 12
CABLE_GUIDE_HEIGHT = 4
FILLET_RADIUS = 1
HOLE_DIAMETER = 5
HOLE_SPACING = 20

knob = s3d.cylinder("knob", OUTER_RADIUS * 2, KNOB_LENGTH)
cavity = s3d.at(s3d.cylinder("cavity cutter", (OUTER_RADIUS - WALL_THICKNESS) * 2, KNOB_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(knob, cavity)
s3d.pocket(knob, s3d.rect(CABLE_GUIDE_WIDTH, CABLE_GUIDE_HEIGHT), depth=CABLE_GUIDE_DEPTH, on=knob.face("top"))
s3d.fillet(knob, FILLET_RADIUS, edges="top")
s3d.hole(knob, HOLE_DIAMETER, depth=WALL_THICKNESS, on=s3d.grid(2, 1, HOLE_SPACING))