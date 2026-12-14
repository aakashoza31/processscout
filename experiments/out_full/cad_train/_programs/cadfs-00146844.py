import sand3d as s3d
import math

STRAIGHT_HALF_LENGTH = 9
END_RADIUS = 8
HOLE_RADIUS = 1.75
BOSS_OUTER_RADIUS = 2.75
PLATE_THICKNESS = 2
BOSS_HEIGHT = 1
CHAMFER_WIDTH = 0.4

ends = s3d.grid(2, 1, 2 * STRAIGHT_HALF_LENGTH)
plate = s3d.extrude("Plate", s3d.slot(2 * (STRAIGHT_HALF_LENGTH + END_RADIUS), 2 * END_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=ends)
bosses = s3d.at(s3d.tube("Bosses", 2 * BOSS_OUTER_RADIUS, 2 * HOLE_RADIUS, BOSS_HEIGHT), on=ends, z=PLATE_THICKNESS)
s3d.join(plate, bosses)
s3d.chamfer(plate, CHAMFER_WIDTH, angle=30)