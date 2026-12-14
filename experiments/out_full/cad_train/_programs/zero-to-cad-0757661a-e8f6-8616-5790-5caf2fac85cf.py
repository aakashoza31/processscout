import sand3d as s3d
import math

BEAM_LENGTH = 80.0
BEAM_HEIGHT = 30.0
BEAM_WIDTH = 20.0
WALL_THICKNESS = 1.0
CORNER_CHAMFER = 0.5
POCKET_HEIGHT = 15.0
POCKET_WIDTH = 12.0
POCKET_DEPTH = 8.0
HOLE_DIAMETER = 3.2
HOLE_MARGIN = 2.0
RIB_HEIGHT = 10.0
INNER_WIDTH = BEAM_WIDTH - 2 * WALL_THICKNESS
INNER_HEIGHT = BEAM_HEIGHT - 2 * WALL_THICKNESS
INNER_LENGTH = BEAM_LENGTH - 2 * WALL_THICKNESS
CAVITY_CHAMFER = max(CORNER_CHAMFER - WALL_THICKNESS * (math.sqrt(2) - 1), 0)

beam = s3d.extrude("Beam", s3d.rect(BEAM_WIDTH, BEAM_HEIGHT, chamfer=CORNER_CHAMFER), BEAM_LENGTH)
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(INNER_WIDTH, INNER_HEIGHT, chamfer=CAVITY_CHAMFER), INNER_LENGTH), z=WALL_THICKNESS)
s3d.cut(beam, cavity)

pocket = s3d.at(s3d.box("Pocket", POCKET_DEPTH + 2 * WALL_THICKNESS, POCKET_WIDTH, POCKET_HEIGHT), x=BEAM_WIDTH / 2 - POCKET_DEPTH / 2 + WALL_THICKNESS, y=0, z=BEAM_LENGTH / 2 - POCKET_HEIGHT / 2)
s3d.cut(beam, pocket)

rib_length = BEAM_LENGTH - 2 * WALL_THICKNESS
rib = s3d.at(s3d.box("Rib", rib_length, WALL_THICKNESS, RIB_HEIGHT), x=-BEAM_WIDTH / 2 - rib_length / 2, y=0, z=BEAM_LENGTH / 2 - RIB_HEIGHT / 2)
s3d.join(beam, rib)

hole_x = BEAM_WIDTH / 2 - WALL_THICKNESS - HOLE_MARGIN
hole_y = BEAM_HEIGHT / 2 - WALL_THICKNESS - HOLE_MARGIN
hole_frames = s3d.grid(6, 4, 2 * hole_x / 5, 2 * hole_y / 3).move(x=-hole_x, y=-hole_y)
s3d.hole(beam, HOLE_DIAMETER, depth=BEAM_LENGTH + 2 * WALL_THICKNESS, on=hole_frames)