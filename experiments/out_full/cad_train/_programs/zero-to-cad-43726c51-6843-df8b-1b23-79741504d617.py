import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
COVER_HEIGHT = 12.0
SHELL_THICKNESS = 2.0
CELL_DIAMETER = 6.0
CHAMFER_DISTANCE = 0.3
MOUNT_TAB_WIDTH = 12.0
MOUNT_TAB_HEIGHT = 5.0
MOUNT_TAB_THICKNESS = 2.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_MARGIN = 2.0

base = s3d.cylinder("Cover", OUTER_DIAMETER, COVER_HEIGHT)
s3d.pocket(base, s3d.circle(OUTER_DIAMETER - 2 * SHELL_THICKNESS), depth=COVER_HEIGHT - SHELL_THICKNESS, on=base.face("top"))
vent_tool = s3d.extrude("Hex vent tool", s3d.polygon(6, CELL_DIAMETER / 2), COVER_HEIGHT + 2)
vent_frames = s3d.grid(15, 13, CELL_DIAMETER * 0.75, CELL_DIAMETER * math.sqrt(3), stagger=True)
vent_frames = vent_frames.move(y=-6 * CELL_DIAMETER * math.sqrt(3))
vent_tools = s3d.at(vent_tool, on=vent_frames)
s3d.cut(base, vent_tools)
outline = s3d.rect(MOUNT_TAB_WIDTH, MOUNT_TAB_THICKNESS, chamfer=CHAMFER_DISTANCE)
mount = s3d.extrude("Mount tab", outline, MOUNT_TAB_HEIGHT)
mount = s3d.at(mount, x=OUTER_DIAMETER / 2 - MOUNT_TAB_WIDTH / 2, z=COVER_HEIGHT / 2 - MOUNT_TAB_HEIGHT / 2)
s3d.join(base, mount)