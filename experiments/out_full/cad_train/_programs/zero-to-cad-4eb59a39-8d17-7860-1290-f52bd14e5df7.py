import sand3d as s3d
import math

OUTER_RADIUS = 30.0
INNER_RADIUS = 20.0
BODY_HEIGHT = 40.0
GRIP_HEIGHT = 15.0
POCKET_DIAMETER = 10.0
POCKET_DEPTH = 12.0
POCKET_OFFSET = 5.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 30.0
MOUNT_HOLE_OFFSET = 12.0

arc_radius = (GRIP_HEIGHT * GRIP_HEIGHT + ((OUTER_RADIUS - INNER_RADIUS) / 2) ** 2) / (2 * GRIP_HEIGHT)
arc_center_z = BODY_HEIGHT + GRIP_HEIGHT - arc_radius
arc_start = math.degrees(math.atan2(BODY_HEIGHT - arc_center_z, (OUTER_RADIUS - INNER_RADIUS) / 2))
arc_end = 180 - arc_start
profile = s3d.poly([(INNER_RADIUS, 0), (OUTER_RADIUS, 0), (OUTER_RADIUS, BODY_HEIGHT), s3d.arc(center=((OUTER_RADIUS + INNER_RADIUS) / 2, arc_center_z), r=arc_radius, start=arc_start, end=arc_end), (INNER_RADIUS, 0)])
body = s3d.revolve("Clamp", profile)
pocket_tool = s3d.at(s3d.cylinder("pocket tool", POCKET_DIAMETER, POCKET_DEPTH + OUTER_RADIUS), x=OUTER_RADIUS - POCKET_DEPTH / 2, y=POCKET_OFFSET, z=BODY_HEIGHT / 2, ry=90)
s3d.cut(body, pocket_tool)
mount_tools = s3d.at(s3d.cylinder("mount tools", MOUNT_HOLE_DIAMETER, 2 * OUTER_RADIUS), on=s3d.grid(1, 2, 0, MOUNT_HOLE_SPACING).move(y=MOUNT_HOLE_OFFSET - MOUNT_HOLE_SPACING / 2), x=0, z=BODY_HEIGHT / 2, ry=90)
s3d.cut(body, mount_tools)