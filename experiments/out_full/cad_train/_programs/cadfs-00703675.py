import sand3d as s3d
import math

LENGTH = 2717.8
WIDTH = 914.4
HEIGHT = 914.4
RAIL_THICKNESS = 88.9
POST_THICKNESS = 38.1
CROSSBAR_HEIGHT = 38.1
TOP_BEAM_WIDTH = 139.7
TOP_BEAM_DEPTH = 38.1
BRACE_THICKNESS = 38.1
BAY_COUNT = 3
BAY_LENGTH = LENGTH / BAY_COUNT

rails = s3d.at(s3d.box("lower rails", LENGTH, RAIL_THICKNESS, RAIL_THICKNESS), on=s3d.grid(1, 2, 0, WIDTH - RAIL_THICKNESS), z=0)
upper_rails = s3d.at(s3d.box("upper rails", LENGTH, RAIL_THICKNESS, RAIL_THICKNESS), on=s3d.grid(1, 2, 0, WIDTH - RAIL_THICKNESS), z=HEIGHT - RAIL_THICKNESS)
posts = s3d.at(s3d.box("uprights", POST_THICKNESS, POST_THICKNESS, HEIGHT), on=s3d.grid(4, 2, BAY_LENGTH, WIDTH - POST_THICKNESS))
top_crossbars = s3d.at(s3d.box("top crossbars", CROSSBAR_HEIGHT, WIDTH, CROSSBAR_HEIGHT), on=s3d.grid(4, 1, BAY_LENGTH), z=HEIGHT - CROSSBAR_HEIGHT)
bottom_crossbars = s3d.at(s3d.box("bottom crossbars", RAIL_THICKNESS, WIDTH, RAIL_THICKNESS), on=s3d.grid(4, 1, BAY_LENGTH), z=0)
top_member = s3d.at(s3d.box("top longitudinal member", LENGTH, TOP_BEAM_WIDTH, TOP_BEAM_DEPTH), y=WIDTH / 2 - TOP_BEAM_WIDTH / 2, z=HEIGHT - TOP_BEAM_DEPTH / 2)

def brace(x0, x1, y, z0, z1):
    dx = x1 - x0
    dz = z1 - z0
    length = math.sqrt(dx * dx + dz * dz)
    member = s3d.box("diagonal brace", length, BRACE_THICKNESS, BRACE_THICKNESS)
    return s3d.at(member, x=(x0 + x1) / 2, y=y, z=(z0 + z1) / 2, ry=-math.degrees(math.atan2(dz, dx)))

b0 = brace(-LENGTH / 2, -LENGTH / 2 + BAY_LENGTH, -WIDTH / 2 + POST_THICKNESS / 2, HEIGHT - POST_THICKNESS, POST_THICKNESS)
b1 = brace(-LENGTH / 2, -LENGTH / 2 + BAY_LENGTH, WIDTH / 2 - POST_THICKNESS / 2, HEIGHT - POST_THICKNESS, POST_THICKNESS)
b2 = brace(-LENGTH / 2 + BAY_LENGTH, -LENGTH / 2 + 2 * BAY_LENGTH, -WIDTH / 2 + POST_THICKNESS / 2, POST_THICKNESS, HEIGHT - POST_THICKNESS)
b3 = brace(-LENGTH / 2 + BAY_LENGTH, -LENGTH / 2 + 2 * BAY_LENGTH, WIDTH / 2 - POST_THICKNESS / 2, POST_THICKNESS, HEIGHT - POST_THICKNESS)
b4 = brace(-LENGTH / 2 + 2 * BAY_LENGTH, LENGTH / 2, -WIDTH / 2 + POST_THICKNESS / 2, HEIGHT - POST_THICKNESS, POST_THICKNESS)
b5 = brace(-LENGTH / 2 + 2 * BAY_LENGTH, LENGTH / 2, WIDTH / 2 - POST_THICKNESS / 2, HEIGHT - POST_THICKNESS, POST_THICKNESS)
s3d.join(*rails, *upper_rails, *posts, *top_crossbars, *bottom_crossbars, top_member, b0, b1, b2, b3, b4, b5)