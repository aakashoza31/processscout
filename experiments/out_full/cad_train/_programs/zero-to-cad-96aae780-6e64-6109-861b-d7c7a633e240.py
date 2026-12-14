import sand3d as s3d

OUTER_RADIUS = 30
WALL_THICKNESS = 5
LENGTH = 60
BEARING_SEAT_RADIUS = 12
BEARING_SEAT_DEPTH = 10
BOSS_WIDTH = 10
BOSS_HEIGHT = 8
BOSS_OFFSET = OUTER_RADIUS - WALL_THICKNESS / 2
CHAMFER_SIZE = 1

shell = s3d.tube("shell", OUTER_RADIUS * 2, (OUTER_RADIUS - WALL_THICKNESS) * 2, LENGTH)

def boss():
    return s3d.extrude("boss", s3d.rect(BOSS_WIDTH, BOSS_WIDTH, chamfer=CHAMFER_SIZE), BOSS_HEIGHT)

bosses = s3d.at(boss(), on=s3d.ring(6, BOSS_OFFSET), z=LENGTH)
s3d.join(shell, bosses)