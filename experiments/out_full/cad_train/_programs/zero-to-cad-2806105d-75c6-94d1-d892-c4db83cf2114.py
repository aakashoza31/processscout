import sand3d as s3d
import math

RAIL_LENGTH = 80.0
RAIL_WIDTH = 20.0
RAIL_HEIGHT = 15.0
WALL_THICKNESS = 2.0
RIB_SPACING = 12.0
RIB_LENGTH = 6.0
RIB_THICKNESS = 1.0
RIB_FILLET = 0.2
OPEN_CHAMFER = 0.5

INNER_WIDTH = RAIL_WIDTH - 2 * WALL_THICKNESS
INNER_HEIGHT = RAIL_HEIGHT - 2 * WALL_THICKNESS
OPEN_WIDTH = INNER_HEIGHT
OPEN_HEIGHT = INNER_WIDTH
NUM_RIBS = int((RAIL_LENGTH - 2 * WALL_THICKNESS) / RIB_SPACING) + 1

channel = s3d.box("Channel", RAIL_WIDTH, RAIL_HEIGHT, RAIL_LENGTH)
cavity = s3d.at(s3d.box("Cavity", INNER_WIDTH, INNER_HEIGHT, RAIL_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(channel, cavity)
opening = s3d.at(s3d.box("Opening", OPEN_WIDTH, WALL_THICKNESS * 2, OPEN_HEIGHT), y=RAIL_HEIGHT / 2 - WALL_THICKNESS)
s3d.cut(channel, opening)
s3d.chamfer(channel, OPEN_CHAMFER, angle=30)

ribs = []
for i in range(NUM_RIBS):
    rib = s3d.box("Rib", INNER_WIDTH, RIB_THICKNESS, RIB_LENGTH)
    rib = s3d.fillet(rib, RIB_FILLET, edges="all")
    ribs.append(s3d.at(rib, z=WALL_THICKNESS + i * RIB_SPACING))
s3d.join(channel, ribs)