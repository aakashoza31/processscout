import sand3d as s3d
import math

OVERALL_LENGTH = 80.0
OVERALL_WIDTH = 30.0
OVERALL_HEIGHT = 20.0
WALL_THICKNESS = 1.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
HOLE_COUNT = 3

part = s3d.box("part", OVERALL_LENGTH, OVERALL_WIDTH, OVERALL_HEIGHT)
s3d.chamfer(part, CHAMFER_SIZE, edges="all", angle=45)
end_frame = s3d.Frame((OVERALL_LENGTH / 2 + WALL_THICKNESS, 0, OVERALL_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(part, HOLE_DIAMETER, depth=OVERALL_LENGTH + 2 * WALL_THICKNESS, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING, on=end_frame))