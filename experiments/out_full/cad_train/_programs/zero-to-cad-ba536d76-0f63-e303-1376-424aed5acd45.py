import sand3d as s3d
import math

OUTER_SIDE = 80.0
PLATE_THICKNESS = 8.0
CENTRAL_HOLE_DIAMETER = 20.0
CORNER_CHAMFER = 3.0
EDGE_FILLET_RADIUS = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 3.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 2.0

TRI_HEIGHT = math.sqrt(3) / 2 * OUTER_SIDE
plate = s3d.extrude("Plate", s3d.poly([(0, 2 * TRI_HEIGHT / 3), (-OUTER_SIDE / 2, -TRI_HEIGHT / 3), (OUTER_SIDE / 2, -TRI_HEIGHT / 3)], chamfer=CORNER_CHAMFER), PLATE_THICKNESS)
s3d.fillet(plate, EDGE_FILLET_RADIUS, edges="top")
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
mount_frames = [s3d.Frame((0, 2 * TRI_HEIGHT / 3 - MOUNT_HOLE_OFFSET, 0)), s3d.Frame((-OUTER_SIDE / 2 + 5, -TRI_HEIGHT / 3 + 5 * math.sqrt(3), 0)), s3d.Frame((OUTER_SIDE / 2 - 5, -TRI_HEIGHT / 3 + 5 * math.sqrt(3), 0))]
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=mount_frames)
groove_side = OUTER_SIDE - 2 * GROOVE_WIDTH
groove = s3d.box("Underside groove tool", groove_side, groove_side, GROOVE_DEPTH + 1)
s3d.cut(plate, groove)