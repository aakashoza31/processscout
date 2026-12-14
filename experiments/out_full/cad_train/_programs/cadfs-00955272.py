import sand3d as s3d
LENGTH = 1840
WIDTH = 750
TOP_THICKNESS = 25
LEG_WIDTH = 25
LEG_INSET = 25
LEG_HEIGHT = 805
RAIL_HEIGHT = 25
RAIL_DEPTH = 25
RAIL_INSET = 25
STRETCHER_DEPTH = 25
STRETCHER_Z = 615
BRACE_WIDTH = 10
BRACE_DROP = 215
BRACE_INSET = 25

def brace_x(x, y, z, turn):
    return s3d.at(s3d.extrude("Corner brace", s3d.rect(BRACE_WIDTH, BRACE_WIDTH), (2 * BRACE_DROP ** 2) ** 0.5, both=True), x=x, y=y, z=z, ry=turn)
def brace_y(x, y, z, turn):
    return s3d.at(s3d.extrude("Corner brace", s3d.rect(BRACE_WIDTH, BRACE_WIDTH), (2 * BRACE_DROP ** 2) ** 0.5, both=True), x=x, y=y, z=z, rx=turn)

table = s3d.at(s3d.box("Desktop", LENGTH, WIDTH, TOP_THICKNESS), z=LEG_HEIGHT)
rails = s3d.at(s3d.box("Long apron", LENGTH - 2 * LEG_INSET, RAIL_DEPTH, RAIL_HEIGHT), on=s3d.grid(1, 2, 0, WIDTH - 2 * RAIL_INSET - RAIL_DEPTH).move(z=LEG_HEIGHT - RAIL_HEIGHT))
legs = s3d.at(s3d.box("Leg", LEG_WIDTH, LEG_WIDTH, LEG_HEIGHT), on=s3d.grid(2, 2, LENGTH - 2 * (LEG_INSET + LEG_WIDTH), WIDTH - 2 * (LEG_INSET + LEG_WIDTH)))
stretchers = s3d.at(s3d.box("End stretcher", LEG_WIDTH, WIDTH - 2 * (LEG_INSET + LEG_WIDTH), STRETCHER_DEPTH), on=s3d.grid(2, 1, LENGTH - 2 * (LEG_INSET + LEG_WIDTH)).move(z=LEG_HEIGHT - STRETCHER_Z - STRETCHER_DEPTH))
zmid = LEG_HEIGHT - BRACE_INSET - BRACE_DROP / 2
xleft = -LENGTH / 2 + LEG_INSET + LEG_WIDTH + BRACE_DROP / 2
yfront = -WIDTH / 2 + LEG_INSET + LEG_WIDTH
yback = WIDTH / 2 - LEG_INSET - LEG_WIDTH
s3d.join(table, rails, legs, stretchers,
 brace_x(xleft, yfront, zmid, 135), brace_x(xleft, yback, zmid, 135),
 brace_x(-xleft, yfront, zmid, -135), brace_x(-xleft, yback, zmid, -135),
 brace_y(-LENGTH / 2 + LEG_INSET + LEG_WIDTH, yfront + BRACE_DROP / 2, zmid, -135),
 brace_y(LENGTH / 2 - LEG_INSET - LEG_WIDTH, yfront + BRACE_DROP / 2, zmid, -135),
 brace_y(-LENGTH / 2 + LEG_INSET + LEG_WIDTH, yback - BRACE_DROP / 2, zmid, 135),
 brace_y(LENGTH / 2 - LEG_INSET - LEG_WIDTH, yback - BRACE_DROP / 2, zmid, 135))
s3d.scale(table, 0.001)
