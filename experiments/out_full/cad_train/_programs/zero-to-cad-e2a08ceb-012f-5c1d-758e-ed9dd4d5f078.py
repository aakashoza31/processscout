import sand3d as s3d
import math

OUTER_RADIUS = 40
HOUSING_LENGTH = 80
WALL_THICKNESS = 4
PISTON_CHAMBER_RADIUS = 12
PISTON_CHAMBER_LENGTH = 30
PISTON_CHAMBER_SPACING = 20
INLET_PORT_RADIUS = 6
INLET_PORT_LENGTH = 15
INLET_PORT_ANGLE = 30
CHAMFER_DISTANCE = 1

housing = s3d.cylinder("housing", 2 * OUTER_RADIUS, HOUSING_LENGTH)
cavity = s3d.cylinder("inner cavity", 2 * (OUTER_RADIUS - WALL_THICKNESS), HOUSING_LENGTH - 2 * WALL_THICKNESS)
s3d.cut(housing, s3d.at(cavity, z=WALL_THICKNESS))
chamber = s3d.cylinder("chamber tool", 2 * PISTON_CHAMBER_RADIUS, PISTON_CHAMBER_LENGTH)
s3d.cut(housing, s3d.at(chamber, z=-PISTON_CHAMBER_SPACING / 2))
inlet = s3d.cylinder("inlet tool", 2 * INLET_PORT_RADIUS, INLET_PORT_LENGTH)
inlet = s3d.at(inlet, x=(OUTER_RADIUS - WALL_THICKNESS / 2) * math.cos(math.radians(INLET_PORT_ANGLE)) + INLET_PORT_LENGTH / 2 * math.sin(math.radians(INLET_PORT_ANGLE)), z=-(OUTER_RADIUS - WALL_THICKNESS / 2) * math.sin(math.radians(INLET_PORT_ANGLE)) + INLET_PORT_LENGTH / 2 * math.cos(math.radians(INLET_PORT_ANGLE)), ry=INLET_PORT_ANGLE)
s3d.cut(housing, inlet)
s3d.chamfer(housing, CHAMFER_DISTANCE, angle=30)