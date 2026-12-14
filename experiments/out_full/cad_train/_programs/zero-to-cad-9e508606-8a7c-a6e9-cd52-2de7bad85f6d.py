import sand3d as s3d
import math

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
THICKNESS = 10.0
CENTRAL_HOLE_DIAMETER = 30.0
RIB_THICKNESS = 5.0
RIB_OFFSET = 10.0
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 4.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0
SLOT_DEPTH = 5.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 5.0
CLEARANCE = 1.0

half_width = OUTER_WIDTH / 2
half_height = OUTER_HEIGHT / 2
corner_radius = math.hypot(half_width - RIB_OFFSET, half_height - RIB_OFFSET)
rib_length = corner_radius - CENTRAL_HOLE_DIAMETER / 2 - CLEARANCE
corners = [s3d.Frame((half_width - RIB_OFFSET, half_height - RIB_OFFSET, 0)).turn(rz=45), s3d.Frame((-half_width + RIB_OFFSET, half_height - RIB_OFFSET, 0)).turn(rz=135), s3d.Frame((-half_width + RIB_OFFSET, -half_height + RIB_OFFSET, 0)).turn(rz=-135), s3d.Frame((half_width - RIB_OFFSET, -half_height + RIB_OFFSET, 0)).turn(rz=-45)]

plate = s3d.box("Base plate", OUTER_WIDTH, OUTER_HEIGHT, THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, OUTER_WIDTH - 2 * RIB_OFFSET, OUTER_HEIGHT - 2 * RIB_OFFSET))
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=THICKNESS + 2, on=plate.face("top").move(y=half_height - SLOT_DEPTH / 2))
ribs = s3d.at(s3d.extrude("Corner rib", s3d.rect(rib_length, RIB_THICKNESS, r=FILLET_RADIUS), THICKNESS), on=corners)
side_ribs = s3d.at(s3d.extrude("Side rib", s3d.rect(rib_length / 2, RIB_THICKNESS), THICKNESS), on=[s3d.Frame((0, half_height - RIB_OFFSET, 0)), s3d.Frame((half_width - RIB_OFFSET, 0, 0)).turn(rz=90), s3d.Frame((0, -half_height + RIB_OFFSET, 0)).turn(rz=180), s3d.Frame((-half_width + RIB_OFFSET, 0, 0)).turn(rz=-90)])
s3d.join(plate, ribs, side_ribs)
