import sand3d as s3d

LEVER_LENGTH = 80.0
LEVER_WIDTH = 20.0
LEVER_THICKNESS = 5.0
BOSS_DIAMETER = 20.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
THREAD_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 9.0
GRIP_NOTCH_WIDTH = 10.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
RIB_SPACING = 15.0

base = s3d.box("lever", LEVER_LENGTH, LEVER_WIDTH, LEVER_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="side")
s3d.chamfer(base, CHAMFER_DISTANCE, angle=20)
s3d.hole(base, THREAD_DIAMETER, on=(LEVER_LENGTH / 2, 0))
notch = s3d.box("grip notch", GRIP_NOTCH_WIDTH, LEVER_WIDTH, LEVER_THICKNESS / 2)
s3d.cut(base, s3d.at(notch, x=LEVER_LENGTH / 4, z=0))
ribs = s3d.at(
    s3d.box("rib", RIB_THICKNESS, LEVER_WIDTH * 0.8, RIB_HEIGHT),
    on=s3d.grid(4, 1, RIB_SPACING).move(x=-1.5),
    z=LEVER_THICKNESS,
)
s3d.join(base, ribs)