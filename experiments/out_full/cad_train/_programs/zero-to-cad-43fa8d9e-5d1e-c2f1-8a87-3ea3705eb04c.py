import sand3d as s3d

WALL_THICKNESS = 4.0
LEG_GAP = 20.0
LEG_HEIGHT = 20.0
TOP_THICKNESS = 4.0
PIN_HOLE_DIAMETER = 4.0
PIN_HOLE_CBORE_DIAMETER = 6.5
PIN_HOLE_CBORE_DEPTH = 3.0
MOUNTING_HOLE_DIAMETER = 3.0
MOUNTING_HOLE_OFFSET = 6.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0
CHAMFER_SIZE = 0.8
TOTAL_WIDTH = 2 * WALL_THICKNESS + LEG_GAP
LEG_X = LEG_GAP / 2 + WALL_THICKNESS / 2
Y_SHIFT = -1.0

body = s3d.extrude("frame", s3d.rect(TOTAL_WIDTH, LEG_HEIGHT), TOP_THICKNESS)
s3d.at(body, y=Y_SHIFT)
opening = s3d.extrude("opening", s3d.rect(LEG_GAP, LEG_HEIGHT - 2 * WALL_THICKNESS), TOP_THICKNESS + 2)
s3d.at(opening, y=Y_SHIFT, z=-1)
s3d.cut(body, opening)
s3d.chamfer(body, CHAMFER_SIZE, edges="top")

def rib(x):
    return s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, TOP_THICKNESS), x=x, y=WALL_THICKNESS + RIB_HEIGHT / 2 + Y_SHIFT, z=TOP_THICKNESS / 2)

s3d.join(body, rib(-LEG_X), rib(LEG_X))
s3d.hole(body, MOUNTING_HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * LEG_X).move(y=MOUNTING_HOLE_OFFSET + Y_SHIFT))