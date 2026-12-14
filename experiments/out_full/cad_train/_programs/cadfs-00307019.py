import sand3d as s3d

X_LEFT = 5.19
BASE_WIDTH = 50.0
WEB_WIDTH = 25.0
Y_OUTER = 40.0
Y_ARM = 8.0
EXTRUSION_DEPTH = 100.0
LARGE_HOLE_RADIUS = 4.0
SMALL_HOLE_RADIUS = 3.0

x_right = X_LEFT + BASE_WIDTH
x_web = X_LEFT + WEB_WIDTH
profile = s3d.poly([
    (X_LEFT, 0),
    (X_LEFT, -Y_OUTER),
    (x_web, -Y_OUTER),
    (x_web, -Y_ARM),
    (x_right, -Y_ARM),
    (x_right, Y_ARM),
    (x_web, Y_ARM),
    (x_web, Y_OUTER),
    (X_LEFT, Y_OUTER),
])
bracket = s3d.extrude("Bracket", profile, EXTRUSION_DEPTH)
# The through-holes run across the bracket's X width, at four Y/Z locations on each side.
for_y_large = s3d.ring(2, 25.0, start=0, angle=180).move(x=0)
# Explicit frames orient the hole axes along X, with their origins at the hole centres.
hole_frames = [
    s3d.Frame((X_LEFT + BASE_WIDTH/2, y, z), normal=(1, 0, 0), up=(0, 0, 1))
    for z, ys in ((25.0, (-25.0, 25.0)), (75.0, (-25.0, 25.0)), (15.0, (-35.0, 35.0)), (85.0, (-35.0, 35.0)))
    for y in ys
]
for frame, z in zip(hole_frames, (25.0,25.0,75.0,75.0,15.0,15.0,85.0,85.0)):
    s3d.hole(bracket, 2 * (LARGE_HOLE_RADIUS if z in (25.0,75.0) else SMALL_HOLE_RADIUS), on=frame)
# Centre x and y; retain base at z=0.