import sand3d as s3d
import math
OUTER_DIAMETER = 80
LENGTH = 40
WALL_THICKNESS = 4
RIB_HEIGHT = 20
RIB_WIDTH = 6
OPENING_WIDTH = 30
OPENING_HEIGHT = 15
CHAMFER_DISTANCE = 1.5
HOLE_DIA = 5
HOLE_COUNT = 4

body = s3d.cylinder("Housing", OUTER_DIAMETER, LENGTH)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top", angle=30)
cavity = s3d.at(s3d.cylinder("Cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
rib = s3d.at(s3d.box("Internal rib", WALL_THICKNESS, RIB_HEIGHT, RIB_WIDTH), x=OUTER_DIAMETER / 2 - WALL_THICKNESS - WALL_THICKNESS / 2, z=LENGTH / 2 - RIB_WIDTH / 2)
s3d.join(body, rib)
opening = s3d.at(s3d.box("Opening cutter", WALL_THICKNESS + 2, OPENING_WIDTH, OPENING_HEIGHT), x=OUTER_DIAMETER / 2 - WALL_THICKNESS / 2, z=LENGTH / 2 - LENGTH / 3 - OPENING_HEIGHT / 2)
s3d.cut(body, opening)
frames = s3d.ring(HOLE_COUNT, OUTER_DIAMETER / 2 - WALL_THICKNESS / 2, on=s3d.Frame().turn(ry=90))
holes = s3d.at(s3d.cylinder("Hole cutter", HOLE_DIA, WALL_THICKNESS + 2), z=LENGTH / 2 - WALL_THICKNESS / 2)
holes = s3d.at(holes, on=frames)
s3d.cut(body, holes)