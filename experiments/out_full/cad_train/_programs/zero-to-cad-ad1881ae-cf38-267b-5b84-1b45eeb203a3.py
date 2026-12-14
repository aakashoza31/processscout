import sand3d as s3d
import math

PLUG_HEIGHT = 50.0
OUTER_RADIUS = 30.0
DRAFT_ANGLE_DEG = 0.5
VENT_DIAMETER = 12.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 22.0
CHAMFER_SIZE = 1.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 20.0
SLOT_DEPTH = 5.0

outer_top_radius = OUTER_RADIUS + PLUG_HEIGHT * math.tan(math.radians(DRAFT_ANGLE_DEG))
profile = [(VENT_DIAMETER / 2, 0), (OUTER_RADIUS, 0), (outer_top_radius - CHAMFER_SIZE, PLUG_HEIGHT - CHAMFER_SIZE), (outer_top_radius - CHAMFER_SIZE, PLUG_HEIGHT), (VENT_DIAMETER / 2 + CHAMFER_SIZE, PLUG_HEIGHT), (VENT_DIAMETER / 2, PLUG_HEIGHT - CHAMFER_SIZE)]
plug = s3d.revolve("plug", profile)
s3d.hole(plug, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))
s3d.pocket(plug, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=SLOT_DEPTH, on=plug.face("top"))