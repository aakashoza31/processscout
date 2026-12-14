import sand3d as s3d

HEX_FLAT_TO_FLAT = 50.0
CAP_HEIGHT = 20.0
WALL_THICKNESS = 4.0
LUG_HEIGHT = 6.0
LUG_DIAMETER = 12.0
MOUNT_HOLE_DIA = 5.0
CHAMFER = 0.6
VENT_SLOT_WIDTH = 6.0
VENT_SLOT_LENGTH = 30.0
HOLE_DIA = 3.0

HEX_RADIUS = HEX_FLAT_TO_FLAT / 3**0.5
HEX_CIRCUMRADIUS = HEX_RADIUS / 2
INNER_HEX_RADIUS = (HEX_CIRCUMRADIUS * 0.866 - WALL_THICKNESS) / 0.866

body = s3d.extrude("Cap", s3d.polygon(6, 2 * HEX_CIRCUMRADIUS), CAP_HEIGHT, on=s3d.Frame().turn(rz=30))
cavity = s3d.extrude("Cavity", s3d.polygon(6, 2 * INNER_HEX_RADIUS), CAP_HEIGHT, on=s3d.Frame().turn(rz=30))
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, MOUNT_HOLE_DIA)
s3d.chamfer(body, CHAMFER)