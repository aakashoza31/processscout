import sand3d as s3d

PLATE_THICKNESS = 6.0
HOLE_RADIUS = 6.25
SLOT_WIDTH = 4.0
BOSS_WIDTH = 15.8
BOSS_LENGTH = 32.0
BOSS_HEIGHT = 4.5
EDGE_FILLET = 0.2
SHOULDER_LENGTH = 4.5

# Rounded coordinate runs defining the triangular perimeter profile.
PLATE_OUTLINE = [(-30, 69), (30, 69), (33.98, 66.34), (37.48, 60.28), (38.05, 55.98), (8.05, -4.02)] + [(5.06, -7.44), (-5.06, -7.44), (-8.05, -4.02), (-38.05, 55.98), (-37.48, 60.28), (-33.98, 66.34)]
plate = s3d.extrude("plate", s3d.poly(PLATE_OUTLINE), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=[(-30, 60), (30, 60), (0, 0)])
angle = 30.96
upper = s3d.box("upper_slot", 15, SLOT_WIDTH, PLATE_THICKNESS + 2)
s3d.cut(plate, s3d.at(upper, x=-20.57, y=65.66, z=2, rz=-angle), s3d.at(s3d.copy(upper), x=39.43, y=65.66, z=2, rz=angle))
lower = s3d.box("lower_slot", SLOT_WIDTH, 13, PLATE_THICKNESS + 2)
s3d.cut(plate, s3d.at(lower, y=-11.75, z=2))
bar = s3d.at(s3d.box("bar", BOSS_WIDTH, BOSS_LENGTH, BOSS_HEIGHT), y=31, z=PLATE_THICKNESS)
front = s3d.at(s3d.box("front_shoulder", BOSS_WIDTH, SHOULDER_LENGTH, BOSS_HEIGHT), y=12.75, z=PLATE_THICKNESS)
rear = s3d.at(s3d.box("rear_shoulder", BOSS_WIDTH, SHOULDER_LENGTH, BOSS_HEIGHT), y=49.25, z=PLATE_THICKNESS)
s3d.join(plate, bar, front, rear)
s3d.chamfer(plate, EDGE_FILLET, angle=25)
