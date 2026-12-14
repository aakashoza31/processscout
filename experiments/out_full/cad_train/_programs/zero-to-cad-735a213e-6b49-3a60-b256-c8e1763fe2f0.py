import sand3d as s3d
import math
RAIL_DIAMETER = 30.0
RAIL_LENGTH = 100.0
GROOVE_POSITION = 60.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
THREAD_DIAM = 8.0
THREAD_LENGTH = 20.0
CHAMFER_SIZE = 0.5
FLANGE_WIDTH = 20.0
FLANGE_THICKNESS = 5.0
MOUNT_HOLE_DIAM = 5.0
MOUNT_SPACING = 40.0
MOUNT_OFFSET = 30.0
MOUNT_ANGLE = 45.0
rail_radius = RAIL_DIAMETER / 2
flange_radius = rail_radius + FLANGE_WIDTH
rail = s3d.at(s3d.cylinder("rail", RAIL_DIAMETER, RAIL_LENGTH - FLANGE_THICKNESS), z=FLANGE_THICKNESS - CHAMFER_SIZE)
flange = s3d.cylinder("flange", flange_radius * 2, FLANGE_THICKNESS)
rail = s3d.join(rail, flange)
rail = s3d.cut(rail, s3d.at(s3d.cylinder("groove tool", RAIL_DIAMETER - 2 * GROOVE_DEPTH, GROOVE_WIDTH), z=GROOVE_POSITION))
rail = s3d.hole(rail, THREAD_DIAM, on=s3d.Frame((0, 0, RAIL_LENGTH - CHAMFER_SIZE)).turn(rx=180), depth=THREAD_LENGTH)
a = math.radians(MOUNT_ANGLE)
x = rail_radius * math.cos(a)
y = rail_radius * math.sin(a)
side1 = s3d.Frame((x, y, MOUNT_OFFSET), normal=(math.cos(a), math.sin(a), 0), up=(0, 0, 1))
side2 = s3d.Frame((-x, y, MOUNT_OFFSET + MOUNT_SPACING), normal=(-math.cos(a), math.sin(a), 0), up=(0, 0, 1))
rail = s3d.hole(rail, MOUNT_HOLE_DIAM, on=[side1, side2], depth=RAIL_DIAMETER)
rail = s3d.chamfer(rail, CHAMFER_SIZE, angle=30)