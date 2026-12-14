import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_HEIGHT = 20.0
SPRUE_RADIUS = 8.0
SPRUE_HEIGHT = 15.0
INLET_LARGE_RADIUS = SPRUE_RADIUS
INLET_SMALL_RADIUS = 4.0
TAPER_HEIGHT = 20.0
TIP_HEIGHT = 10.0
OUTLET_HOLE_DIAMETER = 6.0
OUTLET_OFFSET_X = 12.0
RIB_THICKNESS = 4.0
RIB_WIDTH = BASE_WIDTH - 2 * 5.0
RIB_HEIGHT = BASE_LENGTH - 2 * 5.0
RIB_DEPTH = 6.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 6.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0

part = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT)
rib_x = s3d.at(s3d.box("rib x", RIB_WIDTH, RIB_THICKNESS, RIB_DEPTH), z=BASE_HEIGHT - RIB_DEPTH)
rib_y = s3d.at(s3d.box("rib y", RIB_THICKNESS, RIB_HEIGHT, RIB_DEPTH), z=BASE_HEIGHT - RIB_DEPTH)
s3d.join(part, rib_x, rib_y)
sprue = s3d.at(s3d.cylinder("sprue", 2 * SPRUE_RADIUS, SPRUE_HEIGHT), z=BASE_HEIGHT)
s3d.fillet(sprue, FILLET_RADIUS, edges="top")
s3d.join(part, sprue)
lower = s3d.at(s3d.cylinder("inlet lower", 2 * INLET_LARGE_RADIUS, TIP_HEIGHT), z=BASE_HEIGHT + SPRUE_HEIGHT)
s3d.join(part, lower)
taper = s3d.at(s3d.extrude("inlet taper", s3d.circle(2 * INLET_LARGE_RADIUS), TAPER_HEIGHT, taper=math.degrees(math.atan((INLET_LARGE_RADIUS - INLET_SMALL_RADIUS) / TAPER_HEIGHT))), z=BASE_HEIGHT + SPRUE_HEIGHT + TIP_HEIGHT)
s3d.join(part, taper)
s3d.hole(part, MOUNT_HOLE_DIAMETER, depth=BASE_HEIGHT, on=s3d.grid(2, 2, BASE_LENGTH - 2 * MOUNT_HOLE_OFFSET, BASE_WIDTH - 2 * MOUNT_HOLE_OFFSET))
outlet = s3d.cylinder("outlet cutter", OUTLET_HOLE_DIAMETER, BASE_LENGTH + BASE_HEIGHT)
outlet = s3d.at(outlet, x=-(BASE_LENGTH + BASE_HEIGHT) / 2, y=OUTLET_OFFSET_X, z=BASE_HEIGHT / 2, ry=90)
s3d.cut(part, outlet)
s3d.chamfer(part, CHAMFER_DISTANCE, angle=35)