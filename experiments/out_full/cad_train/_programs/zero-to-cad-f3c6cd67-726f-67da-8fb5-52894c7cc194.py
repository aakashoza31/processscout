import sand3d as s3d

VALVE_LENGTH = 80
VALVE_WIDTH = 40
VALVE_HEIGHT = 30
WALL_THICKNESS = 4
INLET_DIAMETER = 12
OUTLET_DIAMETER = 16
POCKET_WIDTH = 20
POCKET_HEIGHT = 12
POCKET_DEPTH = 10
FILLET_RADIUS = 2
CHAMFER_DISTANCE = 1
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_SPACING = 30

body = s3d.extrude("ValveBody", s3d.rect(VALVE_WIDTH, VALVE_HEIGHT, r=FILLET_RADIUS), VALVE_LENGTH)
s3d.hole(body, INLET_DIAMETER, on=( -VALVE_WIDTH / 2 + WALL_THICKNESS + INLET_DIAMETER / 2, 0))
s3d.hole(body, OUTLET_DIAMETER, on=(VALVE_WIDTH / 2 - WALL_THICKNESS - OUTLET_DIAMETER / 2, 0))
pocket = s3d.box("PocketCutter", POCKET_WIDTH, POCKET_HEIGHT, POCKET_DEPTH + WALL_THICKNESS)
pocket = s3d.at(pocket, z=-(WALL_THICKNESS / 2))
s3d.cut(body, pocket)
mount_frames = s3d.grid(1, 2, 0, MOUNT_HOLE_SPACING).move(z=VALVE_LENGTH / 2)
# Side-facing mounting holes enter from the long sides, along X.
mount_tool = s3d.cylinder("MountHoleTool", MOUNT_HOLE_DIAMETER, VALVE_WIDTH + 2 * WALL_THICKNESS)
mount_tool = s3d.at(mount_tool, ry=90)
s3d.cut(body, s3d.at(mount_tool, on=mount_frames))