import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 2.0
TUBE_LENGTH = 60.0
FILLET_RADIUS = 0.4
TAB_WIDTH = 12.0
TAB_HEIGHT = 8.0
TAB_THICKNESS = 4.0
SCREW_HOLE_DIAMETER = 5.0

body = s3d.cylinder("Tube", OUTER_DIAMETER, TUBE_LENGTH)
cavity = s3d.at(s3d.cylinder("Inner cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, TUBE_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
body = s3d.cut(body, cavity)
tab = s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS)
tab = s3d.at(tab, y=OUTER_DIAMETER / 2 - TAB_THICKNESS / 2, z=-TAB_THICKNESS)
body = s3d.join(body, tab)
body = s3d.hole(body, SCREW_HOLE_DIAMETER, on=s3d.ring(3, OUTER_DIAMETER / 2 - WALL_THICKNESS - 5).move(z=TUBE_LENGTH), depth=TUBE_LENGTH + 2 * WALL_THICKNESS)
body = s3d.fillet(body, FILLET_RADIUS, edges="all")