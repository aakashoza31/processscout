import sand3d as s3d
LENGTH = 80
OVERALL_HEIGHT = 30
OVERALL_WIDTH = 50
WALL_THICKNESS = 4
RIB_HEIGHT = 6
RIB_THICKNESS = 3
RIB_SPACING = 12
RIB_LENGTH = 5
HOLE_DIAMETER = 5
HOLE_SPACING = 20
CHAMFER = 1

body = s3d.box("channel", LENGTH, OVERALL_WIDTH, OVERALL_HEIGHT)
s3d.pocket(body, s3d.rect(LENGTH + 2 * WALL_THICKNESS, OVERALL_WIDTH - 2 * WALL_THICKNESS), depth=OVERALL_HEIGHT - WALL_THICKNESS, on=body.face("bottom"))
s3d.chamfer(body, CHAMFER)

def rib_row(y):
    return s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_LENGTH, RIB_HEIGHT), on=s3d.grid(7, 1, RIB_SPACING).move(y=y, z=WALL_THICKNESS - RIB_HEIGHT / 2))

s3d.join(body, rib_row(OVERALL_WIDTH / 2 + RIB_LENGTH / 2), rib_row(-(OVERALL_WIDTH / 2 + RIB_LENGTH / 2)))
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(5, 1, HOLE_SPACING).move(z=OVERALL_HEIGHT), depth=OVERALL_HEIGHT + 2 * WALL_THICKNESS)