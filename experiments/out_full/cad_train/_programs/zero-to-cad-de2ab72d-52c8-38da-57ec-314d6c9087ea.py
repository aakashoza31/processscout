import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 15.0
WEB_WIDTH = 10.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 30.0
CHAMFER_ANGLE_DEG = 20.0

corner = PLATE_THICKNESS / math.tan(math.radians(CHAMFER_ANGLE_DEG))
plate = s3d.extrude("result", s3d.poly([(-PLATE_LENGTH / 2 + corner, -PLATE_WIDTH / 2), (PLATE_LENGTH / 2 - corner, -PLATE_WIDTH / 2), (PLATE_LENGTH / 2, -PLATE_WIDTH / 2 + corner), (PLATE_LENGTH / 2, PLATE_WIDTH / 2 - corner), (PLATE_LENGTH / 2 - corner, PLATE_WIDTH / 2), (-PLATE_LENGTH / 2 + corner, PLATE_WIDTH / 2), (-PLATE_LENGTH / 2, PLATE_WIDTH / 2 - corner), (-PLATE_LENGTH / 2, -PLATE_WIDTH / 2 + corner)]), PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)