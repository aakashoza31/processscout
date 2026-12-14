import sand3d as s3d
import math
BASE_LENGTH = 80
BASE_WIDTH = 40
BASE_THICKNESS = 10
TOP_LENGTH = 70
TOP_WIDTH = 30
TOP_HEIGHT = 30
WALL_THICKNESS = 5
MOUNT_HOLE_DIAMETER = 6
MOUNT_HOLE_SPACING = 30
RIB_THICKNESS = 3
RIB_HEIGHT = 15
CHAMFER_DISTANCE = 2
outer_draft = math.degrees(math.atan((BASE_LENGTH - (BASE_LENGTH - (BASE_LENGTH - TOP_LENGTH) * (TOP_HEIGHT - CHAMFER_DISTANCE) / TOP_HEIGHT)) / 2 / (TOP_HEIGHT - CHAMFER_DISTANCE)))
outer = s3d.extrude("outer", s3d.rect(BASE_LENGTH, BASE_WIDTH), TOP_HEIGHT, taper=outer_draft)
s3d.chamfer(outer, CHAMFER_DISTANCE, edges="top")
inner_draft = math.degrees(math.atan(WALL_THICKNESS / (TOP_HEIGHT - WALL_THICKNESS)))
inner = s3d.extrude("inner", s3d.rect(BASE_LENGTH - 2 * WALL_THICKNESS, BASE_WIDTH - 2 * WALL_THICKNESS), TOP_HEIGHT - WALL_THICKNESS, taper=inner_draft)
s3d.cut(outer, inner)
s3d.hole(outer, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).turn(rx=90).move(y=BASE_WIDTH / 2, z=TOP_HEIGHT / 2), depth=BASE_WIDTH + 2 * WALL_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, BASE_WIDTH - 2 * WALL_THICKNESS, RIB_HEIGHT), z=WALL_THICKNESS)
s3d.join(outer, rib)