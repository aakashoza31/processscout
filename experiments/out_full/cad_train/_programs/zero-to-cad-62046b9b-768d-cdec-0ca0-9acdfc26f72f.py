import sand3d as s3d
import math
CAP_OUTER_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
SENSOR_DIAMETER = 20.0
SENSOR_RECESS_DEPTH = 8.0
VENT_SLIT_WIDTH = 2.0
VENT_SLIT_LENGTH = 12.0
VENT_SLIT_COUNT = 12
FILLET_RADIUS = 1.0
TAB_WIDTH = 6.0
TAB_LENGTH = 10.0
TAB_HEIGHT = 4.0
shell = s3d.at(s3d.cylinder("Cap", CAP_OUTER_DIAMETER, CAP_HEIGHT), z=WALL_THICKNESS)
cavity = s3d.at(s3d.cylinder("cavity", CAP_OUTER_DIAMETER - 2 * WALL_THICKNESS, CAP_HEIGHT), z=2 * WALL_THICKNESS)
s3d.cut(shell, cavity)
s3d.fillet(shell, FILLET_RADIUS)
tab = s3d.at(s3d.box("mounting tab", TAB_HEIGHT, TAB_WIDTH, TAB_LENGTH), x=TAB_HEIGHT / 2, y=CAP_OUTER_DIAMETER / 2, z=0)
s3d.join(shell, tab)
vent_tool = s3d.box("vent tool", WALL_THICKNESS, VENT_SLIT_WIDTH, VENT_SLIT_LENGTH)
# Vent frame origins in mm, at the source's twelve equal angular intervals in the YZ plane.
vents = s3d.at(vent_tool, on=[s3d.Frame((2.5, 37.5, 5)), s3d.Frame((2.5, 32.48, 23.75)), s3d.Frame((2.5, 18.75, 37.48)), s3d.Frame((2.5, 0, 42.5)), s3d.Frame((2.5, -18.75, 37.48)), s3d.Frame((2.5, -32.48, 23.75)), s3d.Frame((2.5, -37.5, 5)), s3d.Frame((2.5, -32.48, -13.75)), s3d.Frame((2.5, -18.75, -27.48)), s3d.Frame((2.5, 0, -32.5)), s3d.Frame((2.5, 18.75, -27.48)), s3d.Frame((2.5, 32.48, -13.75))])
s3d.cut(shell, vents)
