import sand3d as s3d

CASE_LENGTH = 80.0
CASE_WIDTH = 50.0
CASE_HEIGHT = 20.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 6.0
SLOT_DEPTH = 5.0
CHAMFER_DISTANCE = 0.5
MOUNT_HOLE_DIA = 3.0
MOUNT_HOLE_OFFSET_X = 20.0
MOUNT_HOLE_OFFSET_Y = 15.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 8.0
RIB_SPACING = 30.0
RIB_BOSS_RADIUS = 2.0
SOCKET_DEPTH = 4.0

inner_length = CASE_LENGTH - 2 * WALL_THICKNESS
inner_width = CASE_WIDTH - 2 * WALL_THICKNESS
socket_length = CASE_LENGTH - 4 * WALL_THICKNESS
socket_width = CASE_WIDTH - 4 * WALL_THICKNESS
cutter_extra = WALL_THICKNESS
cutter_height = CASE_HEIGHT + 2 * cutter_extra

case = s3d.box("case", CASE_LENGTH, CASE_WIDTH, CASE_HEIGHT)
interior = s3d.at(s3d.box("interior", inner_length, inner_width, CASE_HEIGHT - WALL_THICKNESS + cutter_extra), z=WALL_THICKNESS)
s3d.cut(case, interior)
slot = s3d.at(s3d.box("slot", SLOT_DEPTH + cutter_extra, SLOT_WIDTH, SLOT_HEIGHT), x=CASE_LENGTH / 2 - SLOT_DEPTH / 2 + cutter_extra / 2, z=CASE_HEIGHT / 2 - SLOT_HEIGHT / 2)
s3d.cut(case, slot)
socket = s3d.at(s3d.box("socket", socket_length, socket_width, SOCKET_DEPTH), z=0)
s3d.cut(case, socket)
s3d.hole(case, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET_X, 2 * MOUNT_HOLE_OFFSET_Y).move(x=-MOUNT_HOLE_OFFSET_X, y=-MOUNT_HOLE_OFFSET_Y))

def rib(x):
    plate = s3d.at(s3d.box("rib", RIB_WIDTH, inner_width, RIB_HEIGHT), x=x)
    boss = s3d.at(s3d.cylinder("boss", 2 * RIB_BOSS_RADIUS, RIB_HEIGHT), x=x)
    s3d.join(plate, boss)
    return plate

s3d.join(case, rib(-RIB_SPACING / 2), rib(RIB_SPACING / 2))
s3d.chamfer(case, CHAMFER_DISTANCE, angle=30)