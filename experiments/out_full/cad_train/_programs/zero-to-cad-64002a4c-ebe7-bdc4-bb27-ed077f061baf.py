import sand3d as s3d

OUTER_DIAMETER = 80.0
BASE_THICKNESS = 5.0
RIM_HEIGHT = 10.0
RIM_OUTER_DIAMETER = 90.0
RECESSED_BOSS_DIAMETER = 20.0
RECESSED_BOSS_DEPTH = 5.0
VENT_ELLIPSE_A = 6.0
VENT_ELLIPSE_B = 3.0
VENT_COUNT = 12
VENT_OFFSET_RADIUS = 25.0
CHAMFER_DIST = 0.5
MOUNTING_HOLE_DIA = 4.0
MOUNTING_HOLE_OFFSET = OUTER_DIAMETER / 2 - 10.0
TOTAL_HEIGHT = BASE_THICKNESS + RIM_HEIGHT

base = s3d.extrude("base", s3d.circle(OUTER_DIAMETER), BASE_THICKNESS)
rim = s3d.at(s3d.extrude("rim", s3d.circle(RIM_OUTER_DIAMETER), RIM_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, rim)
s3d.pocket(base, s3d.circle(RECESSED_BOSS_DIAMETER), depth=RECESSED_BOSS_DEPTH, on=base.face("top"))
vent_tool = s3d.extrude("vent", s3d.ellipse(VENT_ELLIPSE_A * 2, VENT_ELLIPSE_B * 2), TOTAL_HEIGHT + CHAMFER_DIST * 2)
# Vent centers, equally spaced around a 25 mm radius circle; coordinates rounded to 0.01 mm.
vent_frames = [s3d.Frame((25, 0, 0)), s3d.Frame((21.65, 12.5, 0)), s3d.Frame((12.5, 21.65, 0)), s3d.Frame((0, 25, 0)), s3d.Frame((-12.5, 21.65, 0)), s3d.Frame((-21.65, 12.5, 0)), s3d.Frame((-25, 0, 0)), s3d.Frame((-21.65, -12.5, 0)), s3d.Frame((-12.5, -21.65, 0)), s3d.Frame((0, -25, 0)), s3d.Frame((12.5, -21.65, 0)), s3d.Frame((21.65, -12.5, 0))]
vents = s3d.at(vent_tool, on=vent_frames)
s3d.cut(base, vents)
s3d.chamfer(base, CHAMFER_DIST, angle=30)
s3d.hole(base, MOUNTING_HOLE_DIA, depth=TOTAL_HEIGHT + CHAMFER_DIST * 2, on=s3d.grid(2, 2, MOUNTING_HOLE_OFFSET * 2, MOUNTING_HOLE_OFFSET * 2, on=base.face("top")))