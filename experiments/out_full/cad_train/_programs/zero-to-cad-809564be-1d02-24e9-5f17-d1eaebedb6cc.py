import sand3d as s3d

CHANNEL_WIDTH = 80.0
CHANNEL_DEPTH = 30.0
CHANNEL_HEIGHT = 20.0
WALL_THICKNESS = 5.0
RIB_THICKNESS = 3.0
RIB_SPACING = 12.0
RIB_HEIGHT = 12.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.8
HOLE_DIAMETER = 4.0
HOLE_SPACING = 18.0
HOLE_OFFSET = 8.0
NOTCH_WIDTH = 10.0
NOTCH_DEPTH = 3.0

half_w = CHANNEL_WIDTH / 2
half_h = CHANNEL_HEIGHT / 2
wt = WALL_THICKNESS
fr = FILLET_RADIUS
profile = s3d.poly([
    (-half_w, -half_h), (half_w, -half_h),
    (half_w, -half_h + wt), (half_w - wt, -half_h + wt),
    (half_w - wt, half_h - wt - fr),
    (half_w - wt - fr, half_h - wt),
    (-half_w + wt + fr, half_h - wt),
    (-half_w + wt, half_h - wt - fr),
    (-half_w + wt, -half_h + wt), (-half_w, -half_h + wt),
])
channel = s3d.extrude("channel", profile, CHANNEL_DEPTH)
s3d.transform(channel, rx=90, z=half_h)
notch = s3d.at(s3d.box("notch", NOTCH_WIDTH, CHANNEL_DEPTH + WALL_THICKNESS, NOTCH_DEPTH), x=half_w-wt/2, y=-CHANNEL_DEPTH/2, z=half_h-NOTCH_DEPTH/2)
s3d.cut(channel, notch)
s3d.chamfer(channel, CHAMFER_DISTANCE, angle=30)
rib_count = int((CHANNEL_WIDTH-2*wt) // RIB_SPACING)
rib_x_start = -half_w + wt + RIB_SPACING/2
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, CHANNEL_DEPTH, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING).move(x=rib_x_start+(rib_count-1)*RIB_SPACING/2, y=-CHANNEL_DEPTH/2), z=half_h-RIB_HEIGHT/2)
s3d.join(channel, ribs)
hole_count = int((CHANNEL_WIDTH-2*wt) // HOLE_SPACING)
hole_x_start = -half_w + wt + HOLE_SPACING/2
s3d.hole(channel, HOLE_DIAMETER, on=s3d.grid(hole_count, 1, HOLE_SPACING).move(x=hole_x_start+(hole_count-1)*HOLE_SPACING/2, y=-CHANNEL_DEPTH/2, z=half_h+HOLE_OFFSET), depth=CHANNEL_DEPTH+2*WALL_THICKNESS)
s3d.transform(channel, y=CHANNEL_DEPTH/2)