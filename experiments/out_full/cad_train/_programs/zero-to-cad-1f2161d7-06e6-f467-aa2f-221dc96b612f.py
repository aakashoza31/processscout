import sand3d as s3d
CAP_SIDE = 60
CAP_HEIGHT = 15
WALL_THICKNESS = 5
FILLET_RADIUS = 2
RECESS_DEPTH = 8
RECESS_RADIUS = 6
FASTENER_HOLE_DIAMETER = 4
RIB_THICKNESS = 3
RIB_WIDTH = 10
RIB_SPACING = 20
SLOT_LENGTH = 30
SLOT_WIDTH = 4
MOUNT_HOLE_DIAMETER = 3
MOUNT_HOLE_OFFSET = 12

body = s3d.extrude("Cap", s3d.rect(CAP_SIDE, CAP_SIDE, r=FILLET_RADIUS), CAP_HEIGHT)
cavity_height = CAP_HEIGHT - 2 * WALL_THICKNESS
inner_side = CAP_SIDE - 2 * WALL_THICKNESS
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(inner_side, inner_side), cavity_height), z=WALL_THICKNESS)
s3d.cut(body, cavity)
rib_height = CAP_HEIGHT - WALL_THICKNESS
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, rib_height), z=WALL_THICKNESS)
ribs = [s3d.at(s3d.copy(rib), x=-CAP_SIDE / 2 + WALL_THICKNESS + RIB_SPACING / 2), s3d.at(s3d.copy(rib), x=-CAP_SIDE / 2 + WALL_THICKNESS + RIB_SPACING / 2 + RIB_SPACING)]
s3d.join(body, ribs)
s3d.hole(body, FASTENER_HOLE_DIAMETER, cbore=(RECESS_RADIUS * 2, RECESS_DEPTH))
slot = s3d.at(s3d.box("Slot tool", SLOT_LENGTH, WALL_THICKNESS * 2, SLOT_WIDTH), y=-CAP_SIDE / 2 + WALL_THICKNESS / 2, z=CAP_HEIGHT / 2)
s3d.cut(body, slot)
mount_frames = [s3d.Frame((-CAP_SIDE / 2, -CAP_SIDE / 2 + MOUNT_HOLE_OFFSET, CAP_HEIGHT / 2), normal=(-1, 0, 0), up=(0, 0, 1)), s3d.Frame((-CAP_SIDE / 2, CAP_SIDE / 2 - MOUNT_HOLE_OFFSET, CAP_HEIGHT / 2), normal=(-1, 0, 0), up=(0, 0, 1))]
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=mount_frames)
