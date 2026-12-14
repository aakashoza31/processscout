import sand3d as s3d

MAIN_LEN = 60.0
MAIN_WIDTH = 30.0
PROTRUDE_LEN = 20.0
BLOCK_HEIGHT = 12.0
COUNTERBORE_DIA = 12.0
COUNTERBORE_DEPTH = 4.0
SCREW_HOLE_DIA = 6.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 30.0
CHAMFER_SIZE = 0.2
RIB_THICKNESS = 3.0
RIB_HEIGHT = 8.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 20.0

pocket_width = MAIN_LEN * 0.5
pocket_depth = BLOCK_HEIGHT * 0.5
slot_depth = BLOCK_HEIGHT * 0.4
x_shift = PROTRUDE_LEN * 0.5
base = s3d.extrude("base", s3d.rect(MAIN_LEN, MAIN_WIDTH), BLOCK_HEIGHT)
s3d.at(base, x=-x_shift)
end = s3d.at(s3d.extrude("protrusion", s3d.rect(PROTRUDE_LEN, MAIN_WIDTH / 2), BLOCK_HEIGHT), x=MAIN_LEN / 2 + PROTRUDE_LEN / 2 - x_shift)
s3d.join(base, end)
s3d.pocket(base, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=slot_depth, on=base.face("top").move(x=-x_shift))
s3d.chamfer(base, CHAMFER_SIZE)
s3d.hole(base, SCREW_HOLE_DIA, on=(-x_shift, 0))
s3d.hole(base, COUNTERBORE_DIA, cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH), on=(-x_shift, 0))
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(x=-x_shift, y=-MAIN_WIDTH / 4))

def add_rib(ob, x):
    rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, MAIN_WIDTH), x=x, z=0)
    s3d.join(ob, rib)

add_rib(base, -(MAIN_LEN / 2 - RIB_THICKNESS / 2) - x_shift)
add_rib(base, MAIN_LEN / 2 - RIB_THICKNESS / 2 - x_shift)
s3d.pocket(base, s3d.rect(pocket_width, pocket_width), depth=pocket_depth, on=base.face("bottom").move(x=-x_shift))