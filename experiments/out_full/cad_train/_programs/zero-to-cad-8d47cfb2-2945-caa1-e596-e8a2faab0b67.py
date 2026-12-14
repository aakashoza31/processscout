import sand3d as s3d
import math

OUTER_DIAMETER = 90
INNER_DIAMETER = 60
BASE_THICKNESS = 5
RIB_WIDTH = 5
RIB_HEIGHT = 8
RIB_COUNT = 24
SHELL_THICKNESS = 1.5
HOLE_DIAMETER = 4
HOLE_SPACING = 12
CHAMFER_DISTANCE = 0.5

MAX_HOLE_RADIUS = INNER_DIAMETER / 2 - HOLE_DIAMETER / 2
hole_centres = (
    s3d.grid(1).move(y=-MAX_HOLE_RADIUS)
    + s3d.grid(4, px=HOLE_SPACING).move(x=-math.sqrt(MAX_HOLE_RADIUS**2 - 16**2) + 1.5 * HOLE_SPACING, y=-16)
    + s3d.grid(5, px=HOLE_SPACING).move(x=-math.sqrt(MAX_HOLE_RADIUS**2 - 4**2) + 2 * HOLE_SPACING, y=-4)
    + s3d.grid(5, px=HOLE_SPACING).move(x=-math.sqrt(MAX_HOLE_RADIUS**2 - 8**2) + 2 * HOLE_SPACING, y=8)
    + s3d.grid(4, px=HOLE_SPACING).move(x=-math.sqrt(MAX_HOLE_RADIUS**2 - 20**2) + 1.5 * HOLE_SPACING, y=20)
)
plate = s3d.extrude("Perforated plate", s3d.circle(OUTER_DIAMETER), BASE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=hole_centres)
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=45)