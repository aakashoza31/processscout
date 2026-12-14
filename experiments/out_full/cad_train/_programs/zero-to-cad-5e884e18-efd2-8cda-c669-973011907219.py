import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
HEIGHT = 40.0
WALL_THICKNESS = 2.0
OPENING_WIDTH = 30.0
OPENING_HEIGHT = 20.0
OPENING_OFFSET_Y = -10.0
OPENING_FILLET = 0.5
RIB_SPACING = 10.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 25.0

inner_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS
rib_count = max(3, int((2 * math.pi * inner_radius) // RIB_SPACING))

shell = s3d.cylinder("DroneShell", OUTER_DIAMETER, HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(shell, cavity)
opening = s3d.at(s3d.extrude("opening", s3d.rect(OPENING_WIDTH, OPENING_HEIGHT, r=OPENING_FILLET), WALL_THICKNESS * 2), x=OUTER_DIAMETER / 2, y=OPENING_OFFSET_Y, z=HEIGHT / 2)
s3d.cut(shell, opening)
s3d.hole(shell, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET), depth=HEIGHT)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=s3d.ring(rib_count, inner_radius), z=-RIB_HEIGHT)
s3d.join(shell, ribs)
