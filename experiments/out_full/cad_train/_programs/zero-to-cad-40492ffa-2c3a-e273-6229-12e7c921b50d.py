import sand3d as s3d

COVER_LENGTH = 80.0
COVER_WIDTH = 60.0
COVER_THICKNESS = 5.0
EDGE_CHAMFER = 0.5
BOSS_DIAMETER = 30.0
BOSS_DEPTH = 3.0
BOSS_CLEARANCE = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_RADIUS = BOSS_DIAMETER / 2 + 5
KNURL_PITCH = 3.0
KNURL_HEIGHT = 1.0
KNURL_WIDTH = 1.5

cover = s3d.extrude("cover", s3d.rect(COVER_LENGTH, COVER_WIDTH, chamfer=EDGE_CHAMFER), COVER_THICKNESS)
s3d.pocket(cover, s3d.circle(BOSS_DIAMETER - 2 * BOSS_CLEARANCE), depth=BOSS_DEPTH)
s3d.hole(cover, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))
num_x = int((COVER_LENGTH - 2 * EDGE_CHAMFER) / KNURL_PITCH)
num_y = int((COVER_WIDTH - 2 * EDGE_CHAMFER) / KNURL_PITCH)

def bar_row(y):
    bar = s3d.extrude("knurl_bar_row", s3d.rect(KNURL_WIDTH, KNURL_HEIGHT), KNURL_HEIGHT)
    return s3d.at(bar, on=s3d.grid(num_x, 1, KNURL_PITCH).move(x=-0.5, y=y), z=COVER_THICKNESS)

def bar_column(x):
    bar = s3d.extrude("knurl_bar_column", s3d.rect(KNURL_WIDTH, KNURL_HEIGHT), KNURL_HEIGHT)
    return s3d.at(bar, on=s3d.grid(1, num_y, 0, KNURL_PITCH).move(x=x, y=-1), z=COVER_THICKNESS)

bars = [bar_row(COVER_WIDTH / 2 - EDGE_CHAMFER - KNURL_WIDTH / 2), bar_row(-COVER_WIDTH / 2 + EDGE_CHAMFER + KNURL_WIDTH / 2), bar_column(COVER_LENGTH / 2 - EDGE_CHAMFER - KNURL_WIDTH / 2), bar_column(-COVER_LENGTH / 2 + EDGE_CHAMFER + KNURL_WIDTH / 2)]
s3d.join(cover, bars)