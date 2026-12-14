import sand3d as s3d
OUTER_DIAMETER = 80
HUB_RADIUS = 15
PULLEY_WIDTH = 20
BELT_PITCH = 5
NUM_TEETH = 30
TOOTH_HEIGHT = 5
DUAL_TRACK_OFFSET = 8
SHAFT_DIAMETER = 10
MOUNT_TAB_WIDTH = 12
MOUNT_TAB_HEIGHT = 8
MOUNT_TAB_THICKNESS = PULLEY_WIDTH
MOUNT_TAB_HOLE_DIA = 4
CHAMFER_DISTANCE = 0.5

outer_radius = OUTER_DIAMETER / 2
track1_radius = outer_radius - TOOTH_HEIGHT
track2_radius = track1_radius - DUAL_TRACK_OFFSET

def add_track(radius):
    teeth = s3d.at(s3d.box("tooth", TOOTH_HEIGHT, PULLEY_WIDTH, BELT_PITCH * 0.8), on=s3d.ring(NUM_TEETH, radius + TOOTH_HEIGHT / 2), z=(PULLEY_WIDTH - BELT_PITCH * 0.8) / 2)
    s3d.join(pulley, teeth)

pulley = s3d.cylinder("Pulley", OUTER_DIAMETER, PULLEY_WIDTH)
add_track(track1_radius)
add_track(track2_radius)
s3d.hole(pulley, SHAFT_DIAMETER)
tab_radius = HUB_RADIUS + MOUNT_TAB_HEIGHT / 2
s3d.hole(pulley, MOUNT_TAB_HOLE_DIA, on=s3d.ring(3, tab_radius, angle=360))
s3d.chamfer(pulley, CHAMFER_DISTANCE, edges="top")