import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
BODY_LENGTH = 60.0
WALL_THICKNESS = 3.0
INLET_DIAMETER = 25.0
INLET_ANGLE_DEG = 30.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
GROOVE_POSITION = 30.0
FILLET_RADIUS = 5.0
CHAMFER_SIZE = 1.0
BOLT_HOLE_DIAMETER = 6.0
BOLT_SPACING = 40.0
BOLT_OFFSET = 15.0

body = s3d.cylinder("Body", OUTER_DIAMETER, BODY_LENGTH)
cavity = s3d.at(s3d.cylinder("Cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, BODY_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.fillet(body, FILLET_RADIUS, edges="top")
inlet = s3d.at(s3d.cylinder("Inlet cutter", INLET_DIAMETER, BODY_LENGTH + 2 * WALL_THICKNESS), x=(OUTER_DIAMETER / 2 - WALL_THICKNESS / 2) * math.cos(math.radians(INLET_ANGLE_DEG)), y=(OUTER_DIAMETER / 2 - WALL_THICKNESS / 2) * math.sin(math.radians(INLET_ANGLE_DEG)), z=-WALL_THICKNESS)
s3d.cut(body, inlet)
bolts = s3d.at(s3d.cylinder("Bolt cutters", BOLT_HOLE_DIAMETER, BODY_LENGTH + 2 * WALL_THICKNESS), on=s3d.grid(2, 1, BOLT_SPACING).move(y=BOLT_OFFSET), z=-WALL_THICKNESS)
s3d.cut(body, bolts)
s3d.chamfer(body, CHAMFER_SIZE, edges="bottom", angle=30.0)